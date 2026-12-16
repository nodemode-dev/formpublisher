import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

from app.services import agent_lookup, paths, providers, settings, terminal, window_key

agent_lookup.register("opencode", "OpenCode", ("opencode",), setting="opencodeBin", install="curl -fsSL https://opencode.ai/install | bash",
                      install_windows="npm install -g opencode-ai", home=(".opencode/bin",), windows=("home:.opencode/bin",))
agent_lookup.register("ollama", "Ollama", ("ollama",), setting="ollamaBin", install="curl -fsSL https://ollama.com/install.sh | sh",
                      install_windows="irm https://ollama.com/install.ps1 | iex", windows=("local:Programs/Ollama",),
                      mac_files=("Ollama.app/Contents/Resources/ollama",))
agent_lookup.PROGRAMS["grok"]["title"] = "Grok Build"

AGENTS = ("claude", "codex", "opencode", "grok", "cursor", "antigravity", "ollama")
TITLES = {"claude": "Claude Code", "codex": "Codex", "cursor": "Cursor", "antigravity": "Antigravity", "grok": "Grok Build", "opencode": "OpenCode", "ollama": "Ollama"}
INSTALL = {kind: agent_lookup.install(kind) for kind in AGENTS}
OVERRIDES = {"claude": ("FORMPUBLISHER_CLAUDE_BIN",), "codex": ("FORMPUBLISHER_CODEX_BIN",), "cursor": ("FORMPUBLISHER_CURSOR_BIN",), "antigravity": ("FORMPUBLISHER_AGY_BIN",), "grok": ("FORMPUBLISHER_GROK_BIN",),
             "opencode": ("FORMPUBLISHER_OPENCODE_BIN",), "ollama": ("FORMPUBLISHER_OLLAMA_BIN",)}
OPENCODE_SCHEMA = "https://opencode.ai/config.json"
LIST_WAIT = 15.0
ENTRY = "formpublisher_tab"
TABS_FOLDER = "agent-tabs"
KEY_FILE = "tab.key"
SHELL_WAIT = 10.0
CHECK_WAIT = 15.0
CACHE_SECONDS = 30.0
READY_WAIT = 45.0

_cache: dict[str, tuple[float, agent_lookup.Found, bool | None]] = {}
_cache_lock = threading.Lock()
_open_lock = threading.Lock()


class NotInstalled(LookupError):
    pass


class NoInstaller(LookupError):
    pass


def child_env(path: str | None = None) -> dict:
    return agent_lookup.child_env(path, base=terminal.scrubbed_env(), shell_timeout=SHELL_WAIT)


def _signed_in(path: str) -> bool | None:
    try:
        out = agent_lookup.run([path, "auth", "status"], child_env(path), CHECK_WAIT)
        data = json.loads(out.stdout)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    return bool(data.get("loggedIn")) if isinstance(data, dict) and "loggedIn" in data else None


def _locate(kind: str, fresh: bool) -> tuple[agent_lookup.Found, bool | None]:
    found = agent_lookup.find(kind, setting=None, override_vars=OVERRIDES[kind], shell_timeout=SHELL_WAIT, fresh=fresh)
    found = agent_lookup.check(found, child_env(found.path), CHECK_WAIT, fresh)
    signed = _signed_in(found.path) if kind == "claude" and found.state == "runs" else None
    return found, signed


def located(kind: str, fresh: bool = False) -> tuple[agent_lookup.Found, bool | None]:
    now = time.monotonic()
    with _cache_lock:
        kept = _cache.get(kind)
    if kept is not None and not fresh and now - kept[0] < CACHE_SECONDS:
        return kept[1], kept[2]
    found, signed = _locate(kind, fresh)
    with _cache_lock:
        _cache[kind] = (time.monotonic(), found, signed)
    return found, signed


def ollama_setting() -> dict:
    return providers.find(providers.normalised(settings.section("providers")), "ollama") or {}


def status(fresh: bool = False) -> dict:
    out = {}
    for kind in AGENTS:
        found, signed = located(kind, fresh)
        runs = found.state == "runs"
        record = {"installed": runs, "version": found.version if runs else None, "install": "" if runs else INSTALL[kind], "signedIn": signed if kind not in ("antigravity", "opencode", "ollama") else None, "label": TITLES[kind]}
        if found.state == "broken":
            record["note"] = agent_lookup.sentence(found, INSTALL[kind])
        out[kind] = record
    server = ollama_setting()
    if not out["ollama"]["installed"] and server.get("base_url") and providers.answers(server):
        out["ollama"]["note"] = f"An Ollama server answers at {server['base_url']}; choose Ollama in Preferences, Providers to use its models in the Assistant."
    return out


def runnable_kinds() -> list[str]:
    return [kind for kind in AGENTS if located(kind)[0].state == "runs"]


def _usable(kind: str) -> agent_lookup.Found:
    found, _signed = located(kind)
    if found.state != "runs":
        found, _signed = located(kind, fresh=True)
    if found.state != "runs":
        raise NotInstalled(agent_lookup.sentence(found, INSTALL[kind]))
    return found


def server_command(key_file: Path) -> tuple[str, list[str]]:
    if paths.frozen():
        return sys.executable, ["mcp", "--tab-key-file", str(key_file)]
    return sys.executable, [str(paths.backend_dir() / "formpublisher_engine.py"), "mcp", "--tab-key-file", str(key_file)]


def server_env() -> dict:
    return {"FORMPUBLISHER_PORT": str(paths.port()), "FORMPUBLISHER_HOME": str(paths.home())}


def _private_folder(folder: Path) -> None:
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != "nt":
        os.chmod(folder, 0o700)


def _write_private(target: Path, text: str) -> None:
    _private_folder(target.parent)
    temp = target.with_name(f".{target.name}.{os.getpid()}.tmp")
    temp.unlink(missing_ok=True)
    handle = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(handle, "w", encoding="utf-8") as out:
        out.write(text)
    os.replace(temp, target)


def _toml(value: str) -> str:
    return f"'{value}'" if not any(c in value for c in "'\r\n") else json.dumps(value)


def _plain(word: str) -> str:
    return agent_lookup.short_name(word) if any(c in word for c in " \t") else word


def _entry(command: str, args: list[str]) -> dict:
    return {"mcpServers": {ENTRY: {"command": command, "args": args, "env": server_env()}}}


def _merge_entry(target: Path, entry: dict) -> None:
    try:
        kept = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        kept = {}
    if not isinstance(kept, dict):
        kept = {}
    servers = kept.get("mcpServers") if isinstance(kept.get("mcpServers"), dict) else {}
    kept["mcpServers"] = {**servers, **entry["mcpServers"]}
    _write_private(target, json.dumps(kept, indent=2) + "\n")


def _argv(kind: str, path: str, folder: Path, prompt: str | None, resume: str | None, plain: bool = False) -> list[str]:
    command, args = server_command(Path(_plain(str(folder))) / KEY_FILE if plain else folder / KEY_FILE)
    if plain:
        path, command, args = _plain(path), _plain(command), [_plain(a) for a in args]
    config = json.dumps(_entry(command, args), indent=2) + "\n"
    if kind == "claude":
        target = folder / "mcp.json"
        _write_private(target, config)
        cmd = [path, "--mcp-config", target.name if plain else str(target)]
        if resume:
            cmd += ["--resume", resume]
        if prompt:
            cmd += ["--", prompt]
        return cmd
    if kind == "codex":
        base = f"mcp_servers.{ENTRY}"
        listed = "[" + ", ".join(_toml(a) for a in args) + "]"
        table = "{" + ", ".join(f"{k} = {_toml(_plain(v) if plain else v)}" for k, v in server_env().items()) + "}"
        return [path, "-c", f"{base}.command={_toml(command)}", "-c", f"{base}.args={listed}", "-c", f"{base}.env={table}"]
    if kind == "cursor":
        _write_private(folder / ".cursor" / "mcp.json", config)
        return [path]
    if kind == "grok":
        _merge_entry(folder / ".mcp.json", _entry(command, args))
        return [path]
    if kind == "opencode":
        local = {"type": "local", "command": [command, *args], "environment": server_env(), "enabled": True}
        _write_private(folder / "opencode.json", json.dumps({"$schema": OPENCODE_SCHEMA, "mcp": {ENTRY: local}}, indent=2) + "\n")
        return [path]
    if kind == "ollama":
        return ollama_argv(path)
    _write_private(folder / ".agents" / "mcp_config.json", config)
    return [path]


def ollama_argv(path: str) -> list[str]:
    model = str(ollama_setting().get("model") or "")
    if not model:
        try:
            listed = agent_lookup.run([path, "list"], child_env(path), LIST_WAIT)
            rows = [line.split()[0] for line in (listed.stdout or "").splitlines()[1:] if line.strip()]
            model = rows[0] if rows else ""
        except (OSError, subprocess.SubprocessError):
            model = ""
    return [path, "run", model] if model else [path, "list"]


def _launch(kind: str, path: str, folder: Path, prompt: str | None, resume: str | None, env: dict) -> tuple[list[str], str | None]:
    try:
        return agent_lookup.start_argv(_argv(kind, path, folder, prompt, resume), env), None
    except agent_lookup.CommandLineRefused:
        if not agent_lookup.windows():
            raise
    try:
        return agent_lookup.start_argv(_argv(kind, path, folder, prompt, resume, plain=True), env), None
    except agent_lookup.CommandLineRefused:
        if not prompt:
            raise
    return agent_lookup.start_argv(_argv(kind, path, folder, None, resume, plain=True), env), prompt


def type_when_ready(session: terminal.Session, text: str, limit: float = READY_WAIT) -> None:
    def wait() -> None:
        started, seen, still = time.monotonic(), "", 0.0
        while session.alive and time.monotonic() - started < limit:
            time.sleep(0.3)
            now = session.snapshot()[0][-2000:]
            still = still + 0.3 if now and now == seen else 0.0
            seen = now
            if still >= 1.5:
                terminal.paste_into(session.id, text)
                return
    threading.Thread(target=wait, name=f"first-message-{session.id}", daemon=True).start()


def tabs_root() -> Path:
    root = paths.home() / TABS_FOLDER
    _private_folder(root)
    return root


def open_agent(kind: str, cols: int, rows: int, prompt: str | None = None, resume: str | None = None) -> dict:
    with _open_lock:
        if kind == "claude" and prompt and not resume:
            running = terminal.live_claude()
            if running is not None:
                terminal.paste_into(running.id, prompt)
                return running.describe()
        found = _usable(kind)
        sid = terminal.new_id()
        folder = tabs_root() / sid
        _private_folder(folder)
        held = {"token": ""}

        def prepare() -> None:
            window_key.revoke_tab(held["token"])
            held["token"] = window_key.issue_tab()
            _write_private(folder / KEY_FILE, held["token"])

        def ended() -> None:
            window_key.revoke_tab(held["token"])

        def closed() -> None:
            window_key.revoke_tab(held["token"])
            held["token"] = ""
            shutil.rmtree(folder, ignore_errors=True)

        try:
            env = child_env(found.path)
            argv, later = _launch(kind, found.path, folder, prompt if kind == "claude" else None, resume if kind == "claude" else None, env)
            title = f"{TITLES[kind]} (resumed)" if resume else TITLES[kind]
            session = terminal.open_session(kind, title, str(folder), argv, env, cols, rows, found.path,
                                            sid=sid, prepare=prepare, on_exit=[ended], on_close=[closed])
        except Exception:
            closed()
            raise
        if later:
            type_when_ready(session, later)
        return session.describe()


def _forget() -> None:
    agent_lookup.forget()
    with _cache_lock:
        _cache.clear()


def install_tab(kind: str, cols: int, rows: int) -> dict:
    if kind not in AGENTS:
        raise NoInstaller(f"There is no agent program called {kind}.")
    env = child_env()
    argv, line = agent_lookup.install_argv(kind, env), agent_lookup.install(kind)
    if not argv:
        raise NoInstaller(f"FormPublisher has no install command for {TITLES[kind]} on this computer.")
    title = f"Install {TITLES[kind]}"
    with _open_lock:
        running = next((s for s in terminal.SESSIONS.values() if s.kind == "shell" and s.alive and s.title == title), None)
        if running is not None:
            return running.describe()
        session = terminal.open_session("shell", title, str(Path.home()), argv, env, cols, rows, line,
                                        on_exit=[_forget], banner=f"$ {line}\r\n")
    return session.describe()

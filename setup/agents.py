#!/usr/bin/env python3
"""./formpublisher agents: driving FormPublisher in plain language with Claude Code, Codex, Cursor, Antigravity and OpenCode.

  install [--user] [--dry-run] [claude|codex|cursor|antigravity|opencode ...]
                            set the five up for this user account (all by default; --user says so): the formpublisher MCP server
                            (./formpublisher mcp at this folder's absolute path, or the engine program itself in an installed app),
                            the formMCP hub when it is installed, and every skill that teaches an agent (the skillset for changing
                            FormPublisher's own code stays in the repository); Antigravity gets the MCP servers only, in
                            ~/.gemini/config/mcp_config.json, and OpenCode gets them under mcp in ~/.config/opencode/opencode.json;
                            files are backed up before changing and running it again changes nothing
  status                    what this computer has: the five clients, which servers and skills each one has, and formMCP
  sync [--check]            write docs/mcp-tools.json (the MCP tools and the command line's commands) and agents/manifest.json
                            (what FormPublisher offers agents, and the line that starts its tools), mirror every skill under
                            .claude/skills to .agents/skills, check the skill files against the upload gates and check the tool and
                            command counts the documents state; --check changes nothing and exits 1 when anything drifted or fails (for CI)
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".claude" / "skills"
MIRRORS = ROOT / ".agents" / "skills"
if os.environ.get("FORMPUBLISHER_LAUNCHER"):
    LAUNCH, ARGS = os.environ["FORMPUBLISHER_LAUNCHER"], [*json.loads(os.environ.get("FORMPUBLISHER_LAUNCHER_ARGS") or "[]"), "run", "mcp"]
elif os.name == "nt":
    LAUNCH, ARGS = "node", [str(ROOT / "setup" / "mcp_launch.mjs")]
else:
    LAUNCH, ARGS = str(ROOT / "formpublisher"), ["run", "mcp"]
EMOJI = re.compile("[" + "-".join(chr(c) for c in (0x1F000, 0x1FAFF)) + chr(0x2600) + "-" + chr(0x27BF) + chr(0x2B00) + "-" + chr(0x2BFF) + chr(0xFE0F) + chr(0x200D) + "]")
CLIENTS = ("claude", "codex", "cursor", "antigravity", "opencode")
OPENCODE_SCHEMA = "https://opencode.ai/config.json"
ASK_SECONDS = 30
TOOLS_FILE = ROOT / "docs" / "mcp-tools.json"
COUNTED = ("README.md", "docs/MANUAL.md", "AGENTS.md", "CLAUDE.md", ".docs/wiki/*.md", ".claude/skills/**/SKILL.md")
TOOL_COUNT = re.compile(r"\b(\d+)\s+(?:MCP\s+)?tools\b", re.I)
COMMAND_COUNT = re.compile(r"\b(\d+)\s+(?:(?:command[- ]line|CLI)\s+)?commands\b", re.I)
NAME = "formpublisher"
HUB = "formmcp"
HUB_CANDIDATES = (
    ".local/bin/formmcp",
    ".cargo/bin/formmcp",
    "Applications/formMCP.app/Contents/MacOS/formmcp",
    "/Applications/formMCP.app/Contents/MacOS/formmcp",
    "/usr/local/bin/formmcp",
    "/opt/homebrew/bin/formmcp",
    "/usr/bin/formmcp",
)
MANIFEST = ROOT / "agents" / "manifest.json"
DOCK = {
    "present": True,
    "positions": ["bottom", "right"],
    "tabs": ["shell", "claude", "codex", "cursor", "antigravity", "grok", "opencode", "ollama"],
}
DOCK_VERSION = "2.3.1"
LOOKUP = ROOT / "backend" / "app" / "services" / "agent_lookup.py"
LOOKUP_HASHES = {"1.0.1": "62667f9b68b7d101e1896ce617240424e33b7e498c560bc79d45f0ab26c77d51", "1.1.0": "313fcd40541199c920314516026a0b225aeb4915e9a5dc26bf51d1ba05f1da8e", "1.2.0": "83cce4f6826747d70ade7f0340e69602187ca27b8e386e0f913ac06b5bfd911b"}


def skill_names() -> list[str]:
    return sorted(p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()) if SKILLS.is_dir() else []


def user_skills() -> list[str]:
    return [n for n in skill_names() if not n.endswith("-skillset")]


def formmcp_command() -> list[str] | None:
    found = os.environ.get("FORMMCP_BIN") or shutil.which("formmcp")
    if found and os.path.isfile(found):
        return [found, "mcp"]
    home = Path.home()
    sibling = ROOT.parent / "formmcp" / "formmcp"
    for p in [Path(c) if c.startswith("/") else home / c for c in HUB_CANDIDATES] + [sibling]:
        if p.is_file() and os.access(p, os.X_OK):
            return [str(p), "mcp"]
    return None


def servers() -> dict:
    out = {NAME: [LAUNCH, list(ARGS)]}
    found = formmcp_command()
    if found:
        out[HUB] = [found[0], found[1:]]
    return out


def skill_problems() -> list[str]:
    bad = []
    for p in sorted(SKILLS.rglob("*")):
        if not p.is_file() or p.suffix not in (".md", ".json"):
            continue
        rel, text = str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")
        if chr(0x2014) in text:
            bad.append(f"{rel}: contains U+2014")
        if EMOJI.search(text):
            bad.append(f"{rel}: contains an emoji")
        if p.suffix == ".md" and re.search(r"</?[A-Za-z][A-Za-z0-9_.:-]*>", text):
            bad.append(f"{rel}: tag-shaped text in markdown (write [name], not angle brackets)")
        if p.name in ("SKILL.md", "SUB-SKILL.md"):
            head = re.match(r"---\n(.*?)\n---\n", text, re.S)
            fields = dict(re.findall(r"^(name|description): *(.*)$", head.group(1), re.M)) if head else {}
            if not fields.get("name") or not fields.get("description"):
                bad.append(f"{rel}: front matter needs a name and a description")
                continue
            if len(fields["name"]) > 64:
                bad.append(f"{rel}: name over 64 characters")
            if len(fields["description"]) > 1024:
                bad.append(f"{rel}: description over 1024 characters")
            if re.search(r"</?[A-Za-z][^>]*>", fields["name"] + fields["description"]):
                bad.append(f"{rel}: an XML tag in the front matter")
            if ": " in fields["description"] and fields["description"][:1] not in ("'", '"'):
                bad.append(f"{rel}: a colon and space in an unquoted description is not valid YAML")
    return bad


def lookup_problems() -> list[str]:
    rel = LOOKUP.relative_to(ROOT).as_posix()
    try:
        raw = LOOKUP.read_bytes()
    except OSError:
        return [f"{rel}: missing (the shared finder for the agent programs)"]
    said = re.search(rb'^VERSION = "([^"\r\n]+)"\r?$', raw, re.M)
    version = said.group(1).decode("ascii", "replace") if said else "unknown"
    if LOOKUP_HASHES.get(version) != hashlib.sha256(raw).hexdigest():
        return [f"{rel}: does not match the hash recorded for version {version} (the shared finder changes only as a whole new version)"]
    return []


def _first_sentence(text: str) -> str:
    text = " ".join((text or "").split())
    found = re.match(r"(.+?[.!?])(?=\s|$)", text)
    return found.group(1) if found else text


def _tool_class(module, tool) -> str | None:
    said = getattr(module, "TOOL_CLASS", None)
    if isinstance(said, dict) and tool.name in said:
        return str(said[tool.name])
    meta = getattr(tool, "meta", None) or {}
    for key in ("class", "formpublisher/class"):
        if isinstance(meta, dict) and meta.get(key):
            return str(meta[key])
    return None


def tool_list() -> tuple[str, list[str]]:
    import argparse
    import asyncio

    sys.path.insert(0, str(ROOT / "backend"))
    from app import cli, mcp

    notes = []
    tools = sorted(asyncio.run(mcp.build().list_tools()), key=lambda t: t.name)
    rows, classes = [], {}
    for t in tools:
        given = t.annotations.model_dump(by_alias=True, exclude_none=True) if t.annotations else {}
        kind = _tool_class(mcp, t)
        classes[t.name] = kind
        rows.append({"name": t.name, "title": t.title or given.get("title"), "class": kind, "annotations": given, "description": _first_sentence(t.description or "")})
    if all(k is None for k in classes.values()):
        notes.append("backend/app/mcp.py gives no class per tool yet (TOOL_CLASS or meta); docs/mcp-tools.json has class null, run ./formpublisher agents sync again once it does")
    else:
        notes.extend(f"backend/app/mcp.py: tool {n} has no class" for n, k in classes.items() if k is None)
    kinds = [k for k in classes.values() if k]
    counts = {"tools": len(rows)}
    for kind in ("read", "data", "path"):
        counts[kind] = kinds.count(kind) if kinds else None
    for kind in sorted(set(kinds) - {"read", "data", "path"}):
        counts[kind] = kinds.count(kind)
    if getattr(mcp, "HANDSHAKE_PROTOCOL_VERSIONS", None) or getattr(mcp, "MODERN_PROTOCOL_VERSIONS", None):
        protocol = {"from": "backend/app/mcp.py", "handshake": list(getattr(mcp, "HANDSHAKE_PROTOCOL_VERSIONS", ())), "modern": list(getattr(mcp, "MODERN_PROTOCOL_VERSIONS", ()))}
    else:
        from mcp_types import version as sdk

        protocol = {"from": "the mcp SDK", "handshake": list(sdk.HANDSHAKE_PROTOCOL_VERSIONS), "modern": list(sdk.MODERN_PROTOCOL_VERSIONS)}
    parser = cli.build_parser()
    commands = [name for action in parser._actions if isinstance(action, argparse._SubParsersAction) for name in action.choices]
    data = {"generated": "./formpublisher agents sync from backend/app/mcp.py and backend/app/cli.py; do not edit by hand", "counts": counts, "commandCount": len(commands), "commands": commands, "protocol": protocol, "tools": rows}
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n", notes


def _count_files() -> list[Path]:
    seen = []
    for pattern in COUNTED:
        for p in sorted(ROOT.glob(pattern)):
            if p.is_file() and p not in seen:
                seen.append(p)
    return seen


def count_problems(tools: int, commands: int) -> list[str]:
    bad = []
    for p in _count_files():
        rel = p.relative_to(ROOT).as_posix()
        for number, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for pattern, near, want, what in ((TOOL_COUNT, r"\bMCP\b", tools, "MCP tools"), (COMMAND_COUNT, r"command[- ]line|\bCLI\b", commands, "command line commands")):
                for found in pattern.finditer(line):
                    around = line[max(0, found.start() - 80):found.end() + 80]
                    if not re.search(near, around, re.I) or int(found.group(1)) == want:
                        continue
                    bad.append(f"{rel}:{number}: says {found.group(0)!r}, the code has {want} {what}")
    return bad


def _files(folder: Path) -> dict:
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file()}


def skill_entries() -> list[dict]:
    found = []
    for name in skill_names():
        subs = SKILLS / name / "sub-skills"
        found.append({"name": name, "sub_skills": sorted(p.name for p in subs.iterdir() if (p / "SUB-SKILL.md").is_file()) if subs.is_dir() else []})
    return found


def launch_line() -> dict | None:
    sys.path.insert(0, str(ROOT / "backend"))
    import engine_start

    try:
        resources = json.loads((ROOT / "src-tauri" / "tauri.conf.json").read_text(encoding="utf-8"))["bundle"]["resources"]
        entry = (ROOT / "backend" / "formpublisher_engine.py").read_text(encoding="utf-8")
        freeze = (ROOT / "setup" / "freeze_backend").read_text(encoding="utf-8")
    except (OSError, ValueError, KeyError):
        return None
    program = re.search(r"--onedir --name (\S+-engine)\b", freeze)
    answers = re.search(r"if engine_start\.prepare\(\):\n\s+return passthrough\(\"app\.mcp\"", entry)
    return {"binary": program.group(1), "args": list(engine_start.MCP_WORDS[0])} if "engine" in resources and program and answers else None


def manifest_text(tools: list[dict]) -> str:
    launch = launch_line()
    body = {
        "format": "form-agent-manifest",
        "version": 1,
        "app": NAME,
        "mcp": {
            "tools": [t["name"] for t in tools],
            "read_only": [t["name"] for t in tools if t["class"] == "read"],
            "approval_gated": [],
            "transports": ["stdio"],
            **({"launch": launch} if launch else {}),
        },
        "skills": skill_entries(),
        "dock": DOCK,
        "extensions": None,
    }
    return json.dumps(body, indent=2) + "\n"


def sync(check: bool) -> int:
    drift, notes = [], []
    try:
        want, notes = tool_list()
    except Exception as exc:
        want, notes = None, [f"the tool list could not be built from backend/app/mcp.py and backend/app/cli.py: {exc!r}"]
    if want is not None:
        if not TOOLS_FILE.is_file() or TOOLS_FILE.read_text(encoding="utf-8") != want:
            drift.append(str(TOOLS_FILE.relative_to(ROOT)))
            if not check:
                TOOLS_FILE.parent.mkdir(parents=True, exist_ok=True)
                TOOLS_FILE.write_text(want, encoding="utf-8")
        made = json.loads(want)
        offered = manifest_text(made["tools"])
        if not MANIFEST.is_file() or MANIFEST.read_text(encoding="utf-8") != offered:
            drift.append(str(MANIFEST.relative_to(ROOT)))
            if not check:
                MANIFEST.parent.mkdir(parents=True, exist_ok=True)
                MANIFEST.write_text(offered, encoding="utf-8")
        notes += count_problems(made["counts"]["tools"], made["commandCount"])
    names = skill_names()
    for name in names:
        mirror = MIRRORS / name
        if not mirror.exists() or _files(mirror) != _files(SKILLS / name):
            drift.append(str(mirror.relative_to(ROOT)))
            if not check:
                shutil.rmtree(mirror, ignore_errors=True)
                shutil.copytree(SKILLS / name, mirror)
    if MIRRORS.is_dir():
        for stale in sorted(p for p in MIRRORS.iterdir() if p.is_dir() and p.name not in names):
            drift.append(str(stale.relative_to(ROOT)) + " (removed skill)")
            if not check:
                shutil.rmtree(stale, ignore_errors=True)
    problems = skill_problems() + lookup_problems() + [n for n in notes if not n.startswith("backend/app/mcp.py gives no class")]
    for line in notes:
        if line.startswith("backend/app/mcp.py gives no class"):
            print("agents: note: " + line)
    if check:
        print("agents: in step" if not drift else "agents: drifted: " + ", ".join(drift) + " (run ./formpublisher agents sync)")
        for line in problems:
            print("agents: " + line)
        return 1 if drift or problems else 0
    print("agents: " + ("updated " + ", ".join(drift) if drift else "already in step"))
    for line in problems:
        print("agents: " + line)
    return 1 if problems else 0


def _backup(path: Path, dry: bool) -> None:
    if path.exists() and not dry:
        shutil.copy2(path, path.with_name(path.name + f".bak-{time.strftime('%Y%m%d-%H%M%S')}"))


def _copy_skills(root: Path, dry: bool, said: list) -> None:
    for name in user_skills():
        to = root / name
        if to.exists() and _files(to) == _files(SKILLS / name):
            said.append(f"  skill {name} already at {to}")
            continue
        said.append(f"  skill {name} -> {to}")
        if not dry:
            shutil.rmtree(to, ignore_errors=True)
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(SKILLS / name, to)


def _hub_note(said: list) -> None:
    if HUB not in servers():
        said.append("  formMCP is not installed here, so only the formpublisher server is set; install formMCP (https://github.com/nodemode-dev/formmcp) and run this again to reach every Form app's own tools")


def _ask(cmd: list[str], home: Path) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, cwd=str(home), stdin=subprocess.DEVNULL, timeout=ASK_SECONDS)
    except (OSError, subprocess.SubprocessError):
        return None


def install_claude(home: Path, dry: bool, said: list) -> None:
    said.append("Claude Code:")
    claude = shutil.which("claude")
    if claude:
        for name, (cmd, args) in servers().items():
            line = f"claude mcp add --scope user {name} -- {subprocess.list2cmdline([cmd, *args])}"
            have = _ask([claude, "mcp", "get", name], home)
            if have is None:
                said.append(f"  {claude} did not answer `claude mcp get {name}` within {ASK_SECONDS} s; nothing changed, run by hand: {line}")
                continue
            if have.returncode == 0 and cmd in have.stdout and all(a in have.stdout for a in args):
                said.append(f"  MCP server {name} already set (user scope)")
                continue
            said.append(f"  {line}")
            if not dry:
                if have.returncode == 0:
                    _ask([claude, "mcp", "remove", name, "--scope", "user"], home)
                done = _ask([claude, "mcp", "add", "--scope", "user", name, "--", cmd, *args], home)
                if done is None or done.returncode != 0:
                    said.append(f"  that did not finish ({'no answer' if done is None else (done.stderr or done.stdout).strip()[:200]}); run it by hand")
    else:
        said.append(f"  the claude command is not installed here; once it is, run: claude mcp add --scope user {NAME} -- {subprocess.list2cmdline([LAUNCH, *ARGS])}")
    _hub_note(said)
    _copy_skills(home / ".claude" / "skills", dry, said)


def install_codex(home: Path, dry: bool, said: list) -> None:
    said.append("Codex:")
    cfg = Path(os.environ.get("CODEX_HOME", home / ".codex")) / "config.toml"
    text = cfg.read_text(encoding="utf-8") if cfg.exists() else ""
    new = text
    for name, (cmd, args) in servers().items():
        block = f'[mcp_servers.{name}]\ncommand = {json.dumps(cmd, ensure_ascii=False)}\nargs = [{", ".join(json.dumps(a, ensure_ascii=False) for a in args)}]\nstartup_timeout_sec = 90\ntool_timeout_sec = 600\n'
        found = re.search(r"(?ms)^\[mcp_servers\." + re.escape(name) + r"\]\n.*?(?=^\[|\Z)", new)
        if found and found.group(0).strip() == block.strip():
            said.append(f"  MCP server {name} already in {cfg}")
            continue
        said.append(f"  MCP server {name} -> {cfg}")
        new = new[:found.start()] + block + "\n" + new[found.end():] if found else (new.rstrip("\n") + "\n\n" if new.strip() else "") + block
    if new != text and not dry:
        _backup(cfg, dry)
        cfg.parent.mkdir(parents=True, exist_ok=True)
        cfg.write_text(new, encoding="utf-8")
    _hub_note(said)
    _copy_skills(home / ".agents" / "skills", dry, said)


def install_cursor(home: Path, dry: bool, said: list) -> None:
    said.append("Cursor:")
    cfg = home / ".cursor" / "mcp.json"
    raw = cfg.read_text(encoding="utf-8") if cfg.exists() else ""
    data = json.loads(raw) if raw.strip() else {}
    changed = False
    for name, (cmd, args) in servers().items():
        entry = {"command": cmd, "args": args}
        if data.get("mcpServers", {}).get(name) == entry:
            said.append(f"  MCP server {name} already in {cfg}")
            continue
        said.append(f"  MCP server {name} -> {cfg}")
        data.setdefault("mcpServers", {})[name] = entry
        changed = True
    if changed and not dry:
        _backup(cfg, dry)
        cfg.parent.mkdir(parents=True, exist_ok=True)
        cfg.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    _hub_note(said)
    _copy_skills(home / ".agents" / "skills", dry, said)


def antigravity_config(home: Path) -> Path:
    return home / ".gemini" / "config" / "mcp_config.json"


def _spellings(args: list) -> list[list]:
    return [args, [*args[:-2], "mcp"]] if args[-2:] == ["run", "mcp"] else [args]


def _ours(entry: object, cmd: str, args: list) -> bool:
    return isinstance(entry, dict) and entry.get("args") in _spellings(args) and Path(str(entry.get("command", ""))).name == Path(cmd).name


def install_antigravity(home: Path, dry: bool, said: list) -> None:
    said.append("Antigravity:")
    cfg = antigravity_config(home)
    older = home / ".gemini" / "antigravity-cli" / "mcp_config.json"
    if older.exists() and not cfg.exists():
        said.append(f"  an older file was seen at {older} and left alone; the documented file is {cfg}")
    try:
        data = json.loads(cfg.read_text(encoding="utf-8") or "{}") if cfg.exists() else {}
    except ValueError:
        data = None
    if not isinstance(data, dict) or not isinstance(data.get("mcpServers", {}), dict):
        said.append(f"  {cfg} is not an MCP servers file FormPublisher can read; left alone")
        return
    changed = False
    for name, (cmd, args) in servers().items():
        entry = {"command": cmd, "args": args}
        have = data.get("mcpServers", {}).get(name)
        if have == entry:
            said.append(f"  MCP server {name} already in {cfg}")
            continue
        if have is not None and not _ours(have, cmd, args):
            said.append(f"  {cfg} has a server named {name} that FormPublisher did not write; left alone")
            continue
        said.append(f"  MCP server {name} -> {cfg}")
        data.setdefault("mcpServers", {})[name] = entry
        changed = True
    if changed and not dry:
        _backup(cfg, dry)
        cfg.parent.mkdir(parents=True, exist_ok=True)
        part = cfg.with_name(cfg.name + f".part-{os.getpid()}")
        part.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        os.replace(part, cfg)
    _hub_note(said)
    said.append("  skills: Antigravity gets the MCP servers only")


def opencode_config(home: Path) -> Path:
    base = Path(os.environ["XDG_CONFIG_HOME"]) if os.environ.get("XDG_CONFIG_HOME") else home / ".config"
    return base / "opencode" / "opencode.json"


def _opencode_ours(entry: object, cmd: str, args: list) -> bool:
    return isinstance(entry, dict) and isinstance(entry.get("command"), list) and entry["command"][1:] in _spellings(args) and Path(str(entry["command"][0] if entry["command"] else "")).name == Path(cmd).name


def install_opencode(home: Path, dry: bool, said: list) -> None:
    said.append("OpenCode:")
    cfg = opencode_config(home)
    try:
        data = json.loads(cfg.read_text(encoding="utf-8") or "{}") if cfg.exists() else {}
    except ValueError:
        data = None
    if not isinstance(data, dict) or not isinstance(data.get("mcp", {}), dict):
        said.append(f"  {cfg} is not an OpenCode configuration FormPublisher can read; left alone")
        return
    changed = False
    for name, (cmd, args) in servers().items():
        entry = {"type": "local", "command": [cmd, *args], "enabled": True}
        have = data.get("mcp", {}).get(name)
        if have == entry:
            said.append(f"  MCP server {name} already in {cfg}")
            continue
        if have is not None and not _opencode_ours(have, cmd, args):
            said.append(f"  {cfg} has a server named {name} that FormPublisher did not write; left alone")
            continue
        said.append(f"  MCP server {name} -> {cfg}")
        data.setdefault("$schema", OPENCODE_SCHEMA)
        data.setdefault("mcp", {})[name] = entry
        changed = True
    if changed and not dry:
        _backup(cfg, dry)
        cfg.parent.mkdir(parents=True, exist_ok=True)
        part = cfg.with_name(cfg.name + f".part-{os.getpid()}")
        part.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        os.replace(part, cfg)
    _hub_note(said)
    _copy_skills(home / ".agents" / "skills", dry, said)


def _installed_skills(root: Path) -> int:
    return sum(1 for n in user_skills() if (root / n).is_dir() and _files(root / n) == _files(SKILLS / n))


def status() -> int:
    home = Path(os.environ.get("HOME", str(Path.home())))
    want = servers()
    found = formmcp_command()
    print(f"FormPublisher at {ROOT}")
    print(f"MCP entry this writes: {json.dumps({'command': LAUNCH, 'args': ARGS})}")
    print(f"formMCP: {' '.join(found) if found else 'not installed (the family hub that reaches every installed Form app; https://github.com/nodemode-dev/formmcp)'}")
    print(f"skills in this repository: {len(user_skills())} for agents ({len(skill_names())} with the skillset)")
    claude = shutil.which("claude")
    print("Claude Code:")
    print(f"  program: {claude or 'not installed (https://claude.com/claude-code)'}")
    for name in want:
        if claude:
            got = _ask([claude, "mcp", "get", name], home)
            print(f"  MCP {name}: {'no answer from claude mcp get within ' + str(ASK_SECONDS) + ' s' if got is None else 'set (user scope)' if got.returncode == 0 else 'not set'}")
        else:
            print(f"  MCP {name}: unknown without the claude command")
    print(f"  skills in ~/.claude/skills: {_installed_skills(home / '.claude' / 'skills')} of {len(user_skills())} current")
    cfg = Path(os.environ.get("CODEX_HOME", home / ".codex")) / "config.toml"
    text = cfg.read_text(encoding="utf-8") if cfg.exists() else ""
    print("Codex:")
    print(f"  program: {shutil.which('codex') or 'not installed'}")
    for name in want:
        print(f"  MCP {name}: {'set' if f'[mcp_servers.{name}]' in text else 'not set'} in {cfg}")
    print(f"  skills in ~/.agents/skills: {_installed_skills(home / '.agents' / 'skills')} of {len(user_skills())} current")
    cur = home / ".cursor" / "mcp.json"
    data = json.loads(cur.read_text(encoding="utf-8")) if cur.exists() and cur.read_text(encoding="utf-8").strip() else {}
    print("Cursor:")
    print(f"  program: {shutil.which('cursor-agent') or shutil.which('agent') or 'not installed'}")
    for name in want:
        print(f"  MCP {name}: {'set' if name in data.get('mcpServers', {}) else 'not set'} in {cur}")
    print("  skills: Cursor reads ~/.agents/skills, counted above")
    agy = antigravity_config(home)
    try:
        held = json.loads(agy.read_text(encoding="utf-8") or "{}") if agy.exists() else {}
    except ValueError:
        held = None
    print("Antigravity:")
    print(f"  program: {shutil.which('agy') or 'not installed (https://antigravity.google)'}")
    for name in want:
        if not isinstance(held, dict):
            print(f"  MCP {name}: unknown, {agy} is not readable JSON")
            continue
        got = (held.get("mcpServers") or {}).get(name)
        print(f"  MCP {name}: {'set' if got == {'command': want[name][0], 'args': want[name][1]} else 'set to another command' if got else 'not set'} in {agy}")
    print("  skills: none (Antigravity gets the MCP servers only)")
    oc = opencode_config(home)
    try:
        kept = json.loads(oc.read_text(encoding="utf-8") or "{}") if oc.exists() else {}
    except ValueError:
        kept = None
    print("OpenCode:")
    print(f"  program: {shutil.which('opencode') or 'not installed (https://opencode.ai)'}")
    for name in want:
        if not isinstance(kept, dict):
            print(f"  MCP {name}: unknown, {oc} is not readable JSON")
            continue
        got = (kept.get("mcp") or {}).get(name)
        print(f"  MCP {name}: {'set' if got == {'type': 'local', 'command': [want[name][0], *want[name][1]], 'enabled': True} else 'set to another command' if got else 'not set'} in {oc}")
    print("  skills: OpenCode reads ~/.agents/skills, counted above")
    if (ROOT / ".mcp.json").is_file():
        print("This repository's own configuration (.mcp.json, .codex/config.toml, .cursor/mcp.json) is used when an agent starts in this folder.")
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[0] if argv else "install"
    rest = argv[1:]
    if cmd == "sync":
        return sync("--check" in rest)
    if cmd == "status":
        return status()
    if cmd == "install":
        dry = "--dry-run" in rest
        unknown = [a for a in rest if a.startswith("--") and a not in ("--user", "--dry-run")]
        if unknown:
            print(f"agents: unknown option {', '.join(unknown)} (--user or --dry-run)", file=sys.stderr)
            return 2
        which = [a for a in rest if not a.startswith("--")] or list(CLIENTS)
        bad = [w for w in which if w not in CLIENTS]
        if bad:
            print(f"agents: unknown client {', '.join(bad)} (claude, codex, cursor, antigravity or opencode)", file=sys.stderr)
            return 2
        home, said = Path(os.environ.get("HOME", str(Path.home()))), []
        for w in which:
            {"claude": install_claude, "codex": install_codex, "cursor": install_cursor, "antigravity": install_antigravity, "opencode": install_opencode}[w](home, dry, said)
        print(("Would do (dry run):\n" if dry else "") + "\n".join(said))
        if not dry:
            print("\nRestart the clients. Then ask for a site import, for example: import the site open in FormWeb and list its routes.")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

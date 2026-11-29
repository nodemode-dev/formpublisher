import re
import subprocess
from pathlib import Path

from app.services import agent_lookup

SHIM_LIMIT = 64 * 1024
SHIM_TARGET = re.compile(r'("%_prog%"\s+)?"%dp0%\\([^"%*?<>|\r\n]+)"\s+%\*')
SCRIPT_ENDINGS = (".js", ".cjs", ".mjs")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")
CMD_SPECIAL = re.compile(r"[&|<>()^!]")


def _node(shim: Path, env: dict) -> str | None:
    beside = shim.parent / "node.exe"
    if beside.is_file():
        return str(beside)
    for folder in str(env.get("PATH") or env.get("Path") or "").split(";"):
        if folder.strip() and (Path(folder.strip()) / "node.exe").is_file():
            return str(Path(folder.strip()) / "node.exe")
    return None


def shim_target(path: str, env: dict) -> list[str] | None:
    """The program an npm .cmd shim starts, as words to run without the command interpreter, or None."""
    shim = Path(path)
    try:
        if not shim.is_file() or shim.stat().st_size > SHIM_LIMIT:
            return None
        text = shim.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    found = SHIM_TARGET.search(text)
    if found is None:
        return None
    parts = found.group(2).split("\\")
    if any(part in ("", ".", "..") or ":" in part for part in parts):
        return None
    target = shim.parent.joinpath(*parts)
    if not target.is_file():
        return None
    if target.name.lower().endswith(".exe") and not found.group(1):
        return [str(target)]
    if target.name.lower().endswith(SCRIPT_ENDINGS) and found.group(1):
        node = _node(shim, env)
        return [node, str(target)] if node else None
    return None


def _quoted(word: str) -> bool:
    return word == "" or " " in word or "\t" in word


def _refuse(words: list[str]) -> None:
    for word in words:
        if CONTROL.search(word) or "%" in word or '"' in word:
            raise ValueError("A word for this program holds a line break, a control character, % or a double quote, which the Windows command interpreter would change. Leave them out, or install the program so it does not start through a .cmd file.")
    program, rest = words[0], words[1:]
    if CMD_SPECIAL.search(program) or any(CMD_SPECIAL.search(w) and (_quoted(program) or not _quoted(w)) for w in rest):
        raise ValueError("A word for this program holds one of & | < > ( ) ^ !, which the Windows command interpreter would act on. Leave them out, or install the program so it does not start through a .cmd file.")


def start_argv(cmd: list, env: dict, platform: str | None = None) -> list[str]:
    """How an agent program is started. On Windows a .cmd shim is run through its own target where it can be read,
    and through the command interpreter only when every word reaches the program unchanged."""
    words = [str(c) for c in cmd]
    if not agent_lookup.windows(platform) or not words[0].lower().endswith((".cmd", ".bat")):
        return agent_lookup.start_argv(words, env, platform)
    direct = shim_target(words[0], env) if words[0].lower().endswith(".cmd") else None
    if direct is not None:
        return [*direct, *words[1:]]
    _refuse(words)
    return agent_lookup.start_argv(words, env, platform)


def run(cmd: list, env: dict, timeout: float, platform: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(start_argv(cmd, env, platform), capture_output=True, text=True, errors="replace", timeout=timeout, env=env, stdin=subprocess.DEVNULL)

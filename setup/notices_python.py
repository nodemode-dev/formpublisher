import hashlib
import importlib.metadata as md
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from email.parser import Parser
from typing import Dict, List, Optional, Tuple

from packaging.markers import Marker

TARGETS = (
    {"sys_platform": "darwin", "platform_system": "Darwin", "os_name": "posix", "platform_machine": "arm64"},
    {"sys_platform": "darwin", "platform_system": "Darwin", "os_name": "posix", "platform_machine": "x86_64"},
    {"sys_platform": "linux", "platform_system": "Linux", "os_name": "posix", "platform_machine": "x86_64"},
    {"sys_platform": "win32", "platform_system": "Windows", "os_name": "nt", "platform_machine": "AMD64"},
)
WHEEL_PLATFORMS = {"win32": "win_amd64", "linux": "manylinux_2_28_x86_64", "darwin": "macosx_11_0_arm64"}
BUILD_ONLY = frozenset({"pyinstaller", "pyinstaller-hooks-contrib", "altgraph", "macholib", "pefile"})
ENTRY = re.compile(r"^([A-Za-z0-9._-]+)==([^\s;\\]+)\s*(?:;\s*([^\\]+?))?\s*\\?$")
HASH = re.compile(r"--hash=sha256:([0-9a-f]{64})")
LICENCE_NAME = re.compile(r"^(licen[cs]e|copying|notice|authors|copyright|thirdpartynotices)", re.IGNORECASE)
LICENCE_DIR = re.compile(r"(^|/)licen[cs]es?/", re.IGNORECASE)
CODE_SUFFIXES = (".py", ".pyc", ".pyi", ".so", ".dylib", ".pyd", ".dll", ".exe")
Files = List[Tuple[str, str]]


def norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def locked(lock_path: str) -> Dict[str, dict]:
    entries: Dict[str, dict] = {}
    current: Optional[dict] = None
    with open(lock_path, encoding="utf-8") as handle:
        for line in handle:
            match = ENTRY.match(line.strip())
            if match:
                current = {"name": norm(match.group(1)), "version": match.group(2), "marker": (match.group(3) or "").strip(), "hashes": []}
                entries[current["name"]] = current
            if current is not None:
                current["hashes"] += HASH.findall(line)
    return entries


def _platforms(marker: str) -> List[str]:
    if not marker:
        return [target["sys_platform"] for target in TARGETS]
    parsed = Marker(marker)
    return sorted({t["sys_platform"] for t in TARGETS if parsed.evaluate({**t, "python_version": "3.12", "python_full_version": "3.12.0",
                                                                            "implementation_name": "cpython",
                                                                            "platform_python_implementation": "CPython"})})


def shipped(lock_path: str) -> Dict[str, dict]:
    out = {}
    for name, entry in locked(lock_path).items():
        platforms = _platforms(entry["marker"])
        if name not in BUILD_ONLY and platforms:
            out[name] = {**entry, "platforms": platforms}
    return out


def _wanted(path: str) -> bool:
    text = path.replace("\\", "/")
    base = text.rsplit("/", 1)[-1]
    return not text.endswith(CODE_SUFFIXES) and bool(LICENCE_NAME.match(base) or LICENCE_DIR.search(text))


def _dedupe(files: Files) -> Files:
    picked, seen = [], set()
    for name, body in files:
        digest = hashlib.sha256(body.encode()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            picked.append((name, body))
    return picked


def installed(name: str, version: str) -> Optional[Tuple[dict, Files]]:
    try:
        dist = md.distribution(name)
    except md.PackageNotFoundError:
        return None
    if dist.version != version:
        return None
    files = []
    for path in sorted(dist.files or [], key=str):
        if _wanted(str(path)):
            try:
                files.append((str(path).replace("\\", "/"), dist.locate_file(path).read_text(encoding="utf-8", errors="replace")))
            except OSError:
                continue
    return _meta(dist.metadata), _dedupe(files)


def _meta(meta) -> dict:
    licence = next((v.strip() for v in (meta.get("License-Expression"), meta.get("License"))
                    if v and len(v) < 120 and "\n" not in v.strip()), "")
    if not licence:
        classifiers = [c.rsplit("::", 1)[-1].strip() for c in meta.get_all("Classifier") or [] if c.startswith("License ::")]
        licence = ", ".join(classifiers) or "see the licence text"
    urls = [u.split(",", 1)[-1].strip() for u in meta.get_all("Project-URL") or []]
    source = meta.get("Home-page") or (urls[0] if urls else f"https://pypi.org/project/{meta['Name']}/")
    return {"licence": licence, "source": source}


def from_wheel(entry: dict) -> Optional[Tuple[dict, Files]]:
    folder = tempfile.mkdtemp(prefix="notices-wheel-")
    try:
        requirement = os.path.join(folder, "requirement.txt")
        with open(requirement, "w", encoding="utf-8") as handle:
            handle.write(f"{entry['name']}=={entry['version']} " + " ".join(f"--hash=sha256:{h}" for h in entry["hashes"]) + "\n")
        platform = WHEEL_PLATFORMS[entry["platforms"][0]]
        command = [sys.executable, "-m", "pip", "download", "--quiet", "--no-cache-dir", "--no-deps", "--only-binary=:all:", "--require-hashes",
                   "--platform", platform, "--python-version", "3.12", "--implementation", "cp", "--dest", folder, "-r", requirement]
        try:
            subprocess.run(command, check=True, capture_output=True, timeout=600)
        except (OSError, subprocess.SubprocessError):
            return None
        wheels = [n for n in os.listdir(folder) if n.endswith(".whl")]
        return _read_wheel(os.path.join(folder, wheels[0])) if wheels else None
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def _read_wheel(path: str) -> Tuple[dict, Files]:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        meta_name = next(n for n in names if n.endswith(".dist-info/METADATA"))
        meta = Parser().parsestr(archive.read(meta_name).decode("utf-8", "replace"))
        files = [(n, archive.read(n).decode("utf-8", "replace")) for n in sorted(names) if not n.endswith("/") and _wanted(n)]
    return _meta(meta), _dedupe(files)

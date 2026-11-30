import glob
import hashlib
import io
import json
import os
import subprocess
import tarfile
import tomllib
import urllib.request
from typing import Dict, List, Optional, Tuple

LICENCE_PREFIXES = ("LICENSE", "LICENCE", "COPYING", "NOTICE", "COPYRIGHT", "UNLICENSE", "AUTHORS")
CRATE_URL = "https://static.crates.io/crates/{name}/{name}-{version}.crate"
CRATE_CAP = 64 * 1024 * 1024
Crate = Tuple[str, str]


def _packages(lock: str) -> List[dict]:
    with open(lock, "rb") as handle:
        return tomllib.load(handle)["package"]


def locked_crates(workspace: str, root: str) -> List[Crate]:
    packages = _packages(os.path.join(workspace, "Cargo.lock"))
    versions: Dict[str, List[str]] = {}
    for package in packages:
        versions.setdefault(package["name"], []).append(package["version"])
    by_key = {(p["name"], p["version"]): p for p in packages}
    start = next(p for p in packages if p["name"] == root)
    seen, queue = set(), [(start["name"], start["version"])]
    while queue:
        key = queue.pop()
        for spec in by_key[key].get("dependencies", []):
            dep = _dependency(spec, versions)
            if dep not in seen:
                seen.add(dep)
                queue.append(dep)
    return sorted(crate for crate in seen if "source" in by_key[crate])


def checksums(workspace: str) -> Dict[Crate, str]:
    return {(p["name"], p["version"]): p["checksum"] for p in _packages(os.path.join(workspace, "Cargo.lock")) if "checksum" in p}


def _dependency(spec: str, versions: Dict[str, List[str]]) -> Crate:
    parts = spec.split(" ")
    if len(parts) >= 2:
        return parts[0], parts[1]
    return parts[0], versions[parts[0]][0]


def cargo_metadata(workspace: str) -> Dict[Crate, dict]:
    cargo = os.environ.get("CARGO", "cargo")
    command = [cargo, "metadata", "--format-version", "1", "--locked", "--offline"]
    try:
        done = subprocess.run(command, cwd=workspace, capture_output=True, text=True, check=True, timeout=900)
    except (OSError, subprocess.SubprocessError):
        return {}
    return {(p["name"], p["version"]): p for p in json.loads(done.stdout)["packages"]}


def _cargo_home() -> str:
    return os.environ.get("CARGO_HOME") or os.path.join(os.path.expanduser("~"), ".cargo")


def _registry_manifest(crate: Crate) -> Optional[str]:
    found = glob.glob(os.path.join(_cargo_home(), "registry", "src", "*", f"{crate[0]}-{crate[1]}", "Cargo.toml"))
    return found[0] if found else None


def _package_fields(package: dict) -> dict:
    return {"license": package.get("license"), "license_file": package.get("license-file"), "repository": package.get("repository")}


def _from_folder(manifest: str) -> Tuple[dict, List[Tuple[str, str]]]:
    with open(manifest, "rb") as handle:
        fields = _package_fields(tomllib.load(handle).get("package", {}))
    folder = os.path.dirname(manifest)
    names = sorted(n for n in os.listdir(folder) if n.upper().startswith(LICENCE_PREFIXES) and os.path.isfile(os.path.join(folder, n)))
    named = fields.get("license_file")
    if named and named not in names and os.path.isfile(os.path.join(folder, named)):
        names.append(named)
    files = []
    for name in names:
        with open(os.path.join(folder, name), "r", encoding="utf-8", errors="replace") as handle:
            files.append((name, handle.read()))
    return fields, files


def _download(crate: Crate, checksum: str) -> Optional[bytes]:
    url = CRATE_URL.format(name=crate[0], version=crate[1])
    try:
        with urllib.request.urlopen(url, timeout=60) as answer:
            data = answer.read(CRATE_CAP + 1)
    except OSError:
        return None
    if len(data) > CRATE_CAP or hashlib.sha256(data).hexdigest() != checksum:
        return None
    return data


def _from_archive(crate: Crate, data: bytes) -> Tuple[dict, List[Tuple[str, str]]]:
    prefix = f"{crate[0]}-{crate[1]}/"
    fields: dict = {}
    files: List[Tuple[str, str]] = []
    named_files: Dict[str, str] = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for member in archive.getmembers():
            if not member.isfile() or not member.name.startswith(prefix):
                continue
            rel = member.name[len(prefix):]
            if rel == "Cargo.toml":
                fields = _package_fields(tomllib.loads(archive.extractfile(member).read().decode("utf-8", "replace")).get("package", {}))
            elif "/" not in rel and rel.upper().startswith(LICENCE_PREFIXES):
                files.append((rel, archive.extractfile(member).read().decode("utf-8", "replace")))
            else:
                named_files[rel] = member.name
        named = fields.get("license_file")
        if named and named in named_files and named not in dict(files):
            files.append((named, archive.extractfile(named_files[named]).read().decode("utf-8", "replace")))
    return fields, sorted(files)


def describe(crate: Crate, metadata: Dict[Crate, dict], checksum: Optional[str], fetch: bool) -> dict:
    meta = metadata.get(crate, {})
    manifest = meta.get("manifest_path") or _registry_manifest(crate)
    fields, files, state = {}, [], "missing"
    if manifest and os.path.isfile(manifest):
        fields, files = _from_folder(manifest)
        state = "files" if files else "no-files"
    elif fetch and checksum:
        data = _download(crate, checksum)
        if data is not None:
            fields, files = _from_archive(crate, data)
            state = "files" if files else "no-files"
    licence = meta.get("license") or fields.get("license")
    return {
        "licence": licence or ("see licence file" if fields.get("license_file") else "unknown here"),
        "source": meta.get("repository") or fields.get("repository") or f"https://crates.io/crates/{crate[0]}/{crate[1]}",
        "files": files,
        "state": state,
    }


def _source_line(name: str, source: str) -> str:
    fields = dict(line.split(": ", 1) for line in source.splitlines() if ": " in line and not line.startswith(" "))
    if source.startswith("reconstructed"):
        spdx = fields.get("Standard text", "the SPDX licence list")
        return (f"No licence file exists upstream either; the text in {name} is reconstructed from the SPDX "
                f"{fields.get('Declared licence', '')} text ({spdx}) with the holders its Cargo.toml names.")
    refs = [line.split(": ", 1)[1] for line in source.splitlines() if line.startswith("Ref: ")] or ["the published ref"]
    return f"The texts in {name} are the upstream files from {fields.get('Repository', 'its repository')} at {' and '.join(refs)}."


def vendored_texts(texts: str, crate: Crate) -> Optional[Tuple[List[Tuple[str, str]], str]]:
    """Licence texts kept in the repo for a crate whose published archive carries none."""
    folder = os.path.join(texts, f"{crate[0]}-{crate[1]}")
    if not os.path.isdir(folder):
        return None
    files = []
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="replace") as handle:
                files.append((name, handle.read()))
    sources = [body for name, body in files if name == "SOURCE.txt"]
    if not sources or len(files) < 2:
        return None
    where = "setup/licence_texts/crate/" + os.path.basename(folder)
    note = ("The published crate carries no licence file. " + _source_line(where, sources[0])
            + " SOURCE.txt below names each file's upstream address.")
    return files, note

import json
import os
import tempfile
import threading
from pathlib import Path

from app.services import form_secrets, paths, secret_store

FILE_NAME = "keys.json"
ADOPTED = ".adopted"

_asked: set[str] = set()
_held: dict[tuple[str, str], str] = {}
_lock = threading.RLock()


def _path() -> Path:
    return paths.home() / FILE_NAME


def _at(name: str) -> tuple[str, str]:
    return str(paths.home()), name


def _read() -> dict:
    try:
        data = json.loads(_path().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _write(data: dict) -> None:
    fd, temp = tempfile.mkstemp(dir=_path().parent, prefix=".keys-", suffix=".tmp")
    try:
        os.chmod(temp, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle)
        os.replace(temp, _path())
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise


def _note(name: str, value: str) -> None:
    _held[_at(name)] = value
    data = _read()
    wanted = {"last4": value[-4:] if len(value) >= 8 else ""}
    if data.get(name) != wanted:
        _write({**data, name: wanted})


def _drop(name: str) -> None:
    _held.pop(_at(name), None)
    data = _read()
    if data.pop(name, None) is not None:
        _write(data)


def put(name: str, value: str) -> None:
    with _lock:
        secret_store.store().set(name, value)
        _note(name, value)


def get(name: str) -> str | None:
    with _lock:
        held = _held.get(_at(name))
        if held is not None:
            return held
        value = secret_store.store().get(name)
        if value:
            _note(name, value)
        else:
            _drop(name)
        return value


def delete(name: str) -> None:
    with _lock:
        secret_store.store().delete(name)
        _drop(name)


def summary(name: str) -> tuple[bool, str]:
    home = str(paths.home())
    if home not in _asked:
        _asked.add(home)
        try:
            adopt()
        except (form_secrets.SecretsError, OSError):
            pass
    entry = _read().get(name)
    return isinstance(entry, dict), str(entry.get("last4", "")) if isinstance(entry, dict) else ""


def adopt() -> None:
    with _lock:
        data = _read()
        if data.get(ADOPTED) is not True:
            found = {name: {"last4": ""} for name in secret_store.store().names() if name.startswith("provider:")}
            _write({**found, **data, ADOPTED: True})


def store() -> str:
    return "file" if secret_store.android() or form_secrets._keychain() is None else "system"

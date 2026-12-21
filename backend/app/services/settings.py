import json
import os
import re
import threading
from typing import Any

from app.services import paths
from app.services.bus import bus

KEYS = ("theme", "language", "density", "formwebUrl", "checks.chromePath", "receive.autoCheck", "receive.autoBuild", "dock.tourSeen")
FLAGS = ("receive.autoCheck", "receive.autoBuild", "dock.tourSeen")
SECTIONS = ("providers", "assistant")
LOOPBACK_URL = re.compile(r"^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d{1,5})?/?$")
_lock = threading.Lock()


def defaults() -> dict[str, Any]:
    return {
        "theme": "dark",
        "language": "en",
        "density": "comfortable",
        "formwebUrl": paths.formweb_url_default(),
        "receive.autoCheck": False,
        "receive.autoBuild": False,
    }


def _read_all() -> dict:
    try:
        data = json.loads(paths.settings_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _read() -> dict:
    return {k: v for k, v in _read_all().items() if k in KEYS}


def _write(data: dict) -> None:
    kept = {k: v for k, v in _read_all().items() if k in SECTIONS}
    target = paths.settings_file()
    tmp = target.with_suffix(".json.tmp")
    tmp.write_text(json.dumps({**kept, **data}, indent=2, sort_keys=True), encoding="utf-8")
    os.replace(tmp, target)


def section(name: str) -> dict:
    if name not in SECTIONS:
        raise ValueError(f"unknown settings section: {name}")
    with _lock:
        found = _read_all().get(name)
    return found if isinstance(found, dict) else {}


def set_section(name: str, value: dict) -> None:
    if name not in SECTIONS or not isinstance(value, dict):
        raise ValueError(f"unknown settings section: {name}")
    with _lock:
        _write({**_read(), name: value})
    bus.emit("settings.changed", section=name)


def _check(key: str, value: Any) -> Any:
    if key in FLAGS:
        if not isinstance(value, bool):
            raise ValueError(f"{key} must be true or false")
        return value
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string")
    value = value.strip()
    if key == "formwebUrl":
        if not LOOPBACK_URL.match(value):
            raise ValueError("formwebUrl must be an http(s) loopback address such as http://127.0.0.1:8240")
        return value.rstrip("/")
    if key == "checks.chromePath":
        if len(value) > 1024 or "\x00" in value or not os.path.isabs(value):
            raise ValueError("checks.chromePath must be the absolute path of a Chrome executable")
        if not os.path.isfile(value):
            raise ValueError("There is no file at that path.")
        return value
    if len(value) > 64:
        raise ValueError(f"{key} is too long")
    return value


def get() -> dict:
    with _lock:
        return {**defaults(), **_read()}


def value(key: str, default: Any = None) -> Any:
    return get().get(key, default)


def update(patch: dict) -> dict:
    if not isinstance(patch, dict):
        raise ValueError("settings must be an object")
    unknown = sorted(k for k in patch if k not in KEYS)
    if unknown:
        raise ValueError(f"unknown settings: {', '.join(unknown)}")
    with _lock:
        stored = _read()
        for key, item in patch.items():
            if item is None:
                stored.pop(key, None)
            else:
                stored[key] = _check(key, item)
        _write(stored)
        merged = {**defaults(), **stored}
    bus.emit("settings.changed", settings=merged)
    return merged

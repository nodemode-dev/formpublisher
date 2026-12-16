import os
import threading

from app.services import form_secrets, paths

APP_ID = "formpublisher"
ANDROID_ENV = "FORMPUBLISHER_PLATFORM"
NO_ANDROID_KEY = "The app gave the engine no key from the Android Keystore, so saved keys cannot be opened."
_lock = threading.Lock()
_held: dict = {"store": None, "android": None}


def android() -> bool:
    return os.environ.get(ANDROID_ENV, "").strip().lower() == "android"


def use_android_key(key) -> None:
    raw = bytes(key)
    with _lock:
        _held["android"] = raw
        _held["store"] = form_secrets.configure(APP_ID, paths.home(), android_key=raw)


def store() -> form_secrets.Store:
    with _lock:
        current = _held["store"]
        if current is not None and current.data_dir == paths.home():
            return current
        if android():
            if _held["android"] is None:
                raise form_secrets.SecretsError(NO_ANDROID_KEY)
            current = form_secrets.configure(APP_ID, paths.home(), android_key=_held["android"])
        else:
            current = form_secrets.configure(APP_ID, paths.home())
        _held["store"] = current
        return current


def reset() -> None:
    with _lock:
        _held["store"] = None


def kept() -> str:
    return "store" if store().mode() == "keychain" else "file"


def where() -> dict:
    return store().where()

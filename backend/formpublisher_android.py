import importlib
import logging
import os
import socket
import threading
import time
from pathlib import Path

START_LIMIT = 90.0
CORE = "libformweb_core.so"
_HELD: dict = {}


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def _environment(home: str, native: str, port: int) -> Path:
    data = Path(home) / "FormPublisher"
    resources = Path(importlib.import_module("formpublisher_res").__file__).resolve().parent
    os.environ["HOME"] = home
    os.environ["FORMPUBLISHER_PLATFORM"] = "android"
    os.environ["FORMPUBLISHER_DESKTOP"] = "1"
    os.environ["FORMPUBLISHER_HOME"] = str(data)
    os.environ["FORMPUBLISHER_PORT"] = str(port)
    os.environ["FORMPUBLISHER_RESOURCES"] = str(resources)
    os.environ.setdefault("TMPDIR", str(Path(home) / "tmp"))
    Path(os.environ["TMPDIR"]).mkdir(parents=True, exist_ok=True)
    core = Path(native) / CORE if native else None
    if core and core.is_file():
        os.environ["FORMPUBLISHER_FORMWEB_CORE"] = str(core)
    data.mkdir(parents=True, exist_ok=True)
    return data


def start(home: str, native: str = "", secret_key=None) -> str:
    """secret_key: the data key FormSecretKey.load unwrapped with the Android Keystore. It stays in this process;
    it is never put in os.environ or handed to another program."""
    if _HELD.get("address"):
        return _HELD["address"]
    if secret_key is None:
        raise RuntimeError("the app gave the engine no data key from the Android Keystore, so saved keys cannot be opened")
    port = _free_port()
    data = _environment(home, native, port)

    from app.services import secret_store

    secret_store.use_android_key(bytes(secret_key))

    import uvicorn

    log = logging.getLogger("formpublisher")
    from app.main import app
    from app.services import window_key

    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, loop="asyncio", http="h11", ws="wsproto",
                                           lifespan="on", log_level="info", access_log=False, timeout_graceful_shutdown=2))
    failure: list[BaseException] = []

    def serve() -> None:
        try:
            server.run()
        except BaseException as error:
            failure.append(error)
            log.exception("the engine stopped on an error")

    thread = threading.Thread(target=serve, name="formpublisher-engine", daemon=True)
    thread.start()
    deadline = time.monotonic() + START_LIMIT
    while not server.started:
        if failure or not thread.is_alive():
            raise RuntimeError(f"the engine stopped before it served: {failure[0] if failure else 'no reason given'}")
        if time.monotonic() > deadline:
            raise RuntimeError(f"the engine did not start within {int(START_LIMIT)} seconds")
        time.sleep(0.05)
    log.info("android engine serving on 127.0.0.1:%s with data in %s", port, data)
    _HELD.update(server=server, thread=thread, address=f"http://127.0.0.1:{port}\n{window_key.WINDOW_KEY}")
    return _HELD["address"]


def wait() -> None:
    thread = _HELD.get("thread")
    if thread is not None:
        thread.join()
    _HELD.pop("address", None)


def stop() -> None:
    server = _HELD.get("server")
    if server is not None:
        server.should_exit = True

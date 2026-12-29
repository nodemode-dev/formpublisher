import importlib
import json
import logging
import os
import socket
import threading
import time
from pathlib import Path

START_LIMIT = 90.0
CORE = "libformweb_core.so"
COOKIE = "formpublisher-window"
OPEN = ("/api/receive/formweb",)
_HELD: dict = {}


class OwnWindowOnly:
    """Every app on the device can reach 127.0.0.1, so what is under /api/ answers only the app's own window here:
    the window key comes in its header, or for a read or a socket in the cookie the shell sets before the page loads."""

    def __init__(self, app, window_key) -> None:
        from starlette.requests import cookie_parser

        self.app, self.window_key, self.cookies = app, window_key, cookie_parser

    def admits(self, scope) -> bool:
        path = "/" + str(scope.get("path", "")).lstrip("/")
        if not path.startswith("/api/") or path in OPEN:
            return True
        headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope.get("headers", [])}
        if self.window_key.valid(headers.get(self.window_key.HEADER)):
            return True
        return (scope["type"] == "websocket" or scope.get("method") in ("GET", "HEAD")) and self.window_key.valid(self.cookies(headers.get("cookie", "")).get(COOKIE))

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] == "lifespan" or self.admits(scope):
            await self.app(scope, receive, send)
            return
        if scope["type"] == "websocket":
            await send({"type": "websocket.close", "code": 4403})
            return
        body = json.dumps({"detail": self.window_key.REFUSED, "code": "forbidden"}).encode("utf-8")
        await send({"type": "http.response.start", "status": 403, "headers": [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode())]})
        await send({"type": "http.response.body", "body": body})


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

    server = uvicorn.Server(uvicorn.Config(OwnWindowOnly(app, window_key), host="127.0.0.1", port=port, loop="asyncio", http="h11", ws="wsproto",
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

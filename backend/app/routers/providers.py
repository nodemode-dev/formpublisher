import asyncio
import threading
import time
import uuid

from fastapi import APIRouter, Body

from app.services import providers, settings
from app.services.providers import ProviderError

STEPS = 12
KEEP = 8
IDLE = 1800.0
COMMANDS_MAX = 300
TOOL = "run_command"
SYSTEM = ("You are the assistant inside FormPublisher, the Form family's site publisher. It opens what FormWeb makes, previews "
          "every route, runs checks, builds a signed package and prepares a folder per host; it never uploads. You act only "
          f"through the tool {TOOL}, which runs one of the window's own commands, the same ones its menus and keyboard "
          "shortcuts run. A command that is not possible now answers why; say so instead of trying again. Answer in short, "
          "plain sentences and say which commands you ran.")

router = APIRouter(prefix="/api", tags=["providers"])
_talks: dict[str, dict] = {}
_lock = threading.Lock()


def stored() -> tuple[dict, dict]:
    data = providers.normalised(settings.section("providers"))
    raw = settings.section("assistant")
    return data, {"enabled": raw.get("enabled") is True}


def _view(data: dict, assistant: dict) -> dict:
    return {"providers": data, "assistant": assistant, "keys": providers.key_views(data),
            "presets": [{"id": p.id, "name": p.name, "base_url": p.base_url, "local": p.local} for p in providers.PRESETS]}


@router.get("/providers")
def read() -> dict:
    data, assistant = stored()
    return _view(data, assistant)


@router.put("/providers")
def write(body: dict = Body(...)) -> dict:
    data, assistant = stored()
    if "providers" in body:
        data = providers.normalised(body["providers"])
        providers.check(data)
        settings.set_section("providers", data)
    if isinstance(body.get("assistant"), dict):
        assistant = {"enabled": body["assistant"].get("enabled") is True}
        settings.set_section("assistant", assistant)
    return _view(data, assistant)


@router.post("/providers/key")
def set_key(body: dict = Body(...)) -> dict:
    data, assistant = stored()
    pid = str(body.get("id") or "")
    if not providers.find(data, pid):
        raise ProviderError("There is no such provider.", 404, "provider-missing")
    if body.get("key"):
        providers.key_set(pid, str(body["key"]))
    else:
        providers.key_clear(pid)
    return _view(data, assistant)


@router.post("/providers/models")
async def list_models(body: dict = Body(...)) -> dict:
    data, _ = stored()
    p = providers.find(data, str(body.get("id") or ""))
    if p is None:
        raise ProviderError("There is no such provider.", 404, "provider-missing")
    return {"models": await asyncio.to_thread(providers.models, p)}


@router.get("/providers/ollama")
async def ollama() -> dict:
    data, _ = stored()
    p = providers.find(data, "ollama") or {}
    answers = await asyncio.to_thread(providers.answers, p) if p.get("base_url") else False
    return {"address": p.get("base_url") or "", "answers": answers, "model": p.get("model") or "", "active": data["active"] == "ollama"}


def _tool(commands: list[dict]) -> dict:
    ids = [c["id"] for c in commands]
    lines = "\n".join(f"- {c['id']}: {c['label']}{' (' + c['group'] + ')' if c['group'] else ''}{' [not possible now]' if not c['enabled'] else ''}" for c in commands)
    return {"name": TOOL, "description": f"Run one of FormPublisher's commands by its id. The commands:\n{lines}"[:16000],
            "schema": {"type": "object", "properties": {"id": {"type": "string", "enum": ids, "description": "The command's id."}}, "required": ["id"]}}


def _commands(raw: object) -> list[dict]:
    out = []
    for c in raw if isinstance(raw, list) else []:
        if isinstance(c, dict) and isinstance(c.get("id"), str) and c["id"]:
            out.append({"id": c["id"][:80], "label": str(c.get("label") or "")[:200], "group": str(c.get("group") or "")[:60], "enabled": c.get("enabled") is not False})
    return out[:COMMANDS_MAX]


def _tidy() -> None:
    now = time.monotonic()
    for key in [k for k, v in _talks.items() if now - v["at"] > IDLE]:
        _talks.pop(key, None)
    while len(_talks) > KEEP:
        _talks.pop(min(_talks, key=lambda k: _talks[k]["at"]), None)


async def _turn(key: str, held: dict) -> dict:
    p = held["provider"]
    if held["steps"] >= STEPS:
        with _lock:
            _talks.pop(key, None)
        return {"conversation": None, "text": "Stopped after the most steps one question may take; ask again to go on.", "calls": [], "provider": p["name"], "model": p["model"]}
    held["steps"] += 1
    try:
        text, calls = await asyncio.to_thread(held["talk"].step)
    except ProviderError:
        with _lock:
            _talks.pop(key, None)
        raise
    held["calls"] = {c["id"]: c for c in calls}
    held["at"] = time.monotonic()
    if not calls:
        with _lock:
            _talks.pop(key, None)
    return {"conversation": key if calls else None, "text": text, "calls": [{"id": c["id"], "command": str(c["args"].get("id") or "")} for c in calls],
            "provider": p["name"], "model": p["model"]}


@router.post("/assistant/ask")
async def ask(body: dict = Body(...)) -> dict:
    question = str(body.get("question") or "").strip()[:8000]
    if not question:
        raise ProviderError("Ask a question.", 400, "invalid")
    data, assistant = stored()
    if not assistant["enabled"]:
        raise ProviderError("The Assistant is off. Turn it on in Preferences, Providers.", 409, "assistant-off")
    commands = _commands(body.get("commands"))
    if not commands:
        raise ProviderError("The window sent no commands.", 400, "invalid")
    p = providers.find(data)
    talk = providers.Conversation(p, SYSTEM, question, [_tool(commands)])
    key = uuid.uuid4().hex
    held = {"talk": talk, "provider": p, "steps": 0, "calls": {}, "at": time.monotonic()}
    with _lock:
        _tidy()
        _talks[key] = held
    return await _turn(key, held)


@router.post("/assistant/answer")
async def answer(body: dict = Body(...)) -> dict:
    key = str(body.get("conversation") or "")
    with _lock:
        held = _talks.get(key)
    if held is None:
        raise ProviderError("That conversation has ended; ask again.", 404, "conversation-ended")
    given = {str(r.get("id")): str(r.get("text") or "")[:4000] for r in body.get("results") or [] if isinstance(r, dict)}
    held["talk"].answer([(call, given.get(cid, "The window did not run this command.")) for cid, call in held["calls"].items()])
    return await _turn(key, held)

from typing import Literal

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.routers.terminal import _no_pty, _person
from app.services import agent_programs, terminal

router = APIRouter(prefix="/api/agent-programs", tags=["terminal"])


class InstallBody(BaseModel):
    kind: Literal["claude", "codex", "cursor", "antigravity", "grok", "opencode", "ollama"]
    cols: int = 100
    rows: int = 30


@router.get("")
def agent_program_status(fresh: bool = False) -> dict:
    return agent_programs.status(fresh)


@router.post("/install")
def install_program(body: InstallBody, request: Request):
    _person(request)
    if not terminal.available():
        return _no_pty()
    cols, rows = terminal.clamp(body.cols, body.rows)
    try:
        return agent_programs.install_tab(body.kind, cols, rows)
    except agent_programs.NoInstaller as exc:
        return JSONResponse({"detail": str(exc), "code": "no-installer"}, status_code=404)
    except OSError as exc:
        raise HTTPException(status_code=500, detail=f"The install could not start: {exc}")

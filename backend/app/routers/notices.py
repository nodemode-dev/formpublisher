from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse

from app.services import paths

router = APIRouter(prefix="/api/notices", tags=["notices"])

NAME = "THIRD-PARTY-NOTICES.txt"
CAP = 16 * 1024 * 1024


@router.get("", response_class=PlainTextResponse)
def notices() -> PlainTextResponse:
    try:
        with open(paths.resource_dir() / NAME, encoding="utf-8") as handle:
            text = handle.read(CAP + 1)
    except OSError:
        raise HTTPException(404, "The third-party notices are not bundled with this engine.")
    if len(text) > CAP:
        raise HTTPException(500, "The third-party notices file is larger than expected.")
    return PlainTextResponse(text, headers={"Cache-Control": "no-cache"})

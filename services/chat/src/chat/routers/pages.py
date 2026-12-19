from fastapi import APIRouter, Request

from ..auth import CurrentUser
from ..templating import templates

router = APIRouter()


@router.get("/")
async def index(request: Request, user: CurrentUser):
    return templates.TemplateResponse(request, "pages/index.html", {"user": user})

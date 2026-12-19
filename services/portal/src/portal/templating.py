from pathlib import Path

from fastapi.templating import Jinja2Templates

from .config import get_settings

settings = get_settings()

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.globals.update(
    title=settings.title,
    description=settings.description,
    public_url=settings.public_url.rstrip("/"),
    home_url=settings.home_url,
    allow_indexing=settings.allow_indexing,
)

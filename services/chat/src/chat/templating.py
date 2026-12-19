from pathlib import Path

from fastapi.templating import Jinja2Templates

from .config import get_settings

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.globals["title"] = get_settings().title

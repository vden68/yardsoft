from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .config import get_settings
from .db import engine
from .routers import health, pages, seo


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


def create_app() -> FastAPI:
    # Public site: no login and no session, so no Keycloak client either.
    app = FastAPI(title=get_settings().title, lifespan=lifespan, docs_url=None, redoc_url=None)
    app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")

    app.include_router(health.router)
    app.include_router(seo.router)
    app.include_router(pages.router)
    return app


app = create_app()

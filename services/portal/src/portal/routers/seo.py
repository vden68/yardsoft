from fastapi import APIRouter
from fastapi.responses import PlainTextResponse, Response

from ..config import get_settings

router = APIRouter()

# Public pages listed in the sitemap; extend as pages are added.
SITEMAP_PATHS = ["/"]


@router.get("/robots.txt", response_class=PlainTextResponse)
async def robots():
    settings = get_settings()
    if not settings.allow_indexing:
        return "User-agent: *\nDisallow: /\n"
    return f"User-agent: *\nAllow: /\nSitemap: {settings.public_url.rstrip('/')}/sitemap.xml\n"


@router.get("/sitemap.xml")
async def sitemap():
    base = get_settings().public_url.rstrip("/")
    urls = "".join(f"<url><loc>{base}{path}</loc></url>" for path in SITEMAP_PATHS)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    )
    return Response(xml, media_type="application/xml")

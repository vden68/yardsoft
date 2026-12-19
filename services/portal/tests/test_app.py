from portal.config import get_settings


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_is_public_and_not_indexed_by_default(client):
    response = client.get("/")

    assert response.status_code == 200
    assert '<meta name="robots" content="noindex, nofollow">' in response.text
    assert '<link rel="canonical" href="http://portal.localhost/">' in response.text


def test_robots_disallows_everything_when_indexing_is_off(client):
    response = client.get("/robots.txt")

    assert response.text == "User-agent: *\nDisallow: /\n"


def test_robots_points_to_sitemap_when_indexing_is_on(client, monkeypatch):
    monkeypatch.setattr(get_settings(), "allow_indexing", True)

    response = client.get("/robots.txt")

    assert "Allow: /" in response.text
    assert "Sitemap: http://portal.localhost/sitemap.xml" in response.text


def test_sitemap_lists_public_pages(client):
    response = client.get("/sitemap.xml")

    assert response.headers["content-type"] == "application/xml"
    assert "<loc>http://portal.localhost/</loc>" in response.text

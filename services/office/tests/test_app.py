def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_redirects_anonymous_to_login(client):
    response = client.get("/")

    assert response.status_code == 307
    assert response.headers["location"].endswith("/login")

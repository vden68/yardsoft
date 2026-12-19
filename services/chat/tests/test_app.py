import pytest
from fastapi import status
from starlette.websockets import WebSocketDisconnect


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_websocket_rejects_anonymous(client):
    with pytest.raises(WebSocketDisconnect) as exc_info, client.websocket_connect("/ws") as ws:
        ws.receive_text()

    assert exc_info.value.code == status.WS_1008_POLICY_VIOLATION


def test_index_redirects_anonymous_to_login(client):
    response = client.get("/")

    assert response.status_code == 307
    assert response.headers["location"].endswith("/login")

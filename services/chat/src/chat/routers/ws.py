from fastapi import APIRouter, WebSocket, WebSocketDisconnect, status

from ..config import get_settings
from ..hub import hub

router = APIRouter()


@router.websocket("/ws")
async def chat_socket(websocket: WebSocket):
    # The session cookie is sent with the WebSocket handshake, so the same login applies here.
    user = websocket.session.get("user")
    if user is None or not set(user["roles"]) & set(get_settings().allowed_roles):
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    await hub.connect(websocket)
    try:
        while True:
            text = (await websocket.receive_text()).strip()
            if text:
                await hub.broadcast({"author": user["name"], "text": text})
    except WebSocketDisconnect:
        hub.disconnect(websocket)

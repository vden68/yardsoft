from fastapi import WebSocket, WebSocketDisconnect


class Hub:
    """Delivers messages to every connected client of this process.

    In-memory only: with several replicas each one sees just its own clients,
    so scaling out requires a Redis pub/sub implementation of the same interface.
    """

    def __init__(self) -> None:
        self._clients: set[WebSocket] = set()

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self._clients.add(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        self._clients.discard(websocket)

    async def broadcast(self, message: dict) -> None:
        for client in list(self._clients):
            try:
                await client.send_json(message)
            except (WebSocketDisconnect, RuntimeError):
                # A peer that went away must not break delivery to the others.
                self.disconnect(client)


hub = Hub()

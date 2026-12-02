import uuid
import uvicorn
from fastapi import WebSocket, WebSocketDisconnect
from fastapi import FastAPI


app = FastAPI()


class ConnectionManager:
    def __init__(self) -> None:
        self.connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.connections.append(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        self.connections.remove(websocket)

    async def broadcast(self, message) -> None:
        for ws in self.connections:
            try:
                await ws.send_json(message)
            except Exception:
                self.disconnect(ws)


'''manager = ConnectionManager()


@app.websocket("/ws")
async def ws_client(ws: WebSocket):
    await manager.connect(ws)
    try:
        while True:
            await ws.receive_json()
    except WebSocketDisconnect:
        manager.disconnect(ws)


if __name__ == "__main__":
    uvicorn.run("connection_manager:app", host="127.0.0.1", port=9000)'''






import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from src.routers.student_router import router as student_router
from src.core.infrastructure.database import init_db
from src.core.infrastructure.connection_manager import manager


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(student_router)


@app.websocket("/ws")
async def websocket_connection(ws: WebSocket):
    await manager.connect(ws)
    try:
        while True:
            await ws.receive_json()
    except WebSocketDisconnect:
        manager.disconnect(ws)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)


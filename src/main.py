import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import JSONResponse
from src.core.infrastructure.connection_manager import manager
from src.core.infrastructure.database import init_db
from src.routers.student_router import router as student_router
from src.routers.instructor_router import router as instructor_router
from src.core.infrastructure.exceptions.domain_exceptions import DomainError


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(student_router)
app.include_router(instructor_router)


@app.exception_handler(DomainError)
async def domain_error_handler(request: Request, exc: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": str(exc.status_code),
            "detail": str(exc.detail),
            "message": str(exc.message)
        },
    )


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


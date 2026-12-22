from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.core.config import settings
from backend.core.exceptions.domain_exceptions import DomainError
from backend.core.infrastructure.connection_manager import manager
from backend.routers import (
    department_router,
    grade_router,
    group_router,
    instructor_router,
    student_router,
    subject_router,
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield

app = FastAPI(lifespan=lifespan, title=settings.APP_NAME)
app.include_router(student_router)
app.include_router(instructor_router)
app.include_router(department_router)
app.include_router(group_router)
app.include_router(subject_router)
app.include_router(grade_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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
    uvicorn.run(
        app="backend.main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=True
    )

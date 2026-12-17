from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.core.config import settings

from src.core.infrastructure.connection_manager import manager
from src.core.exceptions.domain_exceptions import DomainError
from src.core.exceptions.validation_exceptions import ValidationException
from src.routers.instructor_router import router as instructor_router
from src.routers.student_router import router as student_router
from src.routers.department_router import router as department_router
from src.routers.group_router import router as group_router
from src.routers.subject_router import router as subject_router
from src.routers.grade_router import router as grade_router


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


'''@app.exception_handler()
async def request_validation_error_handler(request: Request, exc: ValidationException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": str(exc.status_code),
            "detail": str(exc.detail)
        }
    )'''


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
        app="main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=True
    )


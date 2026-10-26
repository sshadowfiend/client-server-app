from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from src.routers.student_router import router as student_router
from src.core.infrastructure.database import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(student_router)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)


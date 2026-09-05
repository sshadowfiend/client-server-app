from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from src.models.department_orm import DepartmentORM
from src.models.instructor_orm import InstructorORM
from src.models.group_orm import GroupORM
from src.models.student_orm import StudentORM
from src.models.subject_orm import SubjectORM
from src.models.utils.secodary_tables import subject_student, subject_group
from src.routers.student_router import router as student_router
from src.core.database import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(student_router)





if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)

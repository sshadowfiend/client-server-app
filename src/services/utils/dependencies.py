from typing import Annotated
from fastapi import Depends
from src.services.student_service import StudentService
from src.core.infrastructure.database import SessionDep


async def get_student_service(db: SessionDep) -> StudentService:
    return StudentService(db=db)


StudentServiceDep = Annotated[StudentService, Depends(get_student_service)]

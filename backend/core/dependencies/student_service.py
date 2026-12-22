from typing import Annotated

from fastapi import Depends

from backend.services import StudentService

from .session import SessionDep


async def get_student_service(db: SessionDep) -> StudentService:
    return StudentService(db=db)


StudentServiceDep = Annotated[StudentService, Depends(get_student_service)]

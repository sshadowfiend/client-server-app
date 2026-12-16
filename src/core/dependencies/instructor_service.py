from typing import Annotated

from fastapi import Depends

from .session import SessionDep
from src.services.instructor_service import InstructorService


async def get_instructor_service(db: SessionDep) -> InstructorService:
    return InstructorService(db=db)


InstructorServiceDep = Annotated[InstructorService, Depends(get_instructor_service)]

from typing import Annotated

from fastapi import Depends

from src.services.instructor_service import InstructorService

from .session import SessionDep


async def get_instructor_service(db: SessionDep) -> InstructorService:
    return InstructorService(db=db)


InstructorServiceDep = Annotated[InstructorService, Depends(get_instructor_service)]

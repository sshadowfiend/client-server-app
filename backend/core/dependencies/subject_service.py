from typing import Annotated

from fastapi import Depends

from src.services.subject_service import SubjectService

from .session import SessionDep


async def get_subject_service(db: SessionDep) -> SubjectService:
    return SubjectService(db=db)


SubjectServiceDep = Annotated[SubjectService, Depends(get_subject_service)]

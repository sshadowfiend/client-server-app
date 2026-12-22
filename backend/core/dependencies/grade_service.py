from typing import Annotated

from fastapi import Depends

from backend.services import GradeService

from .session import SessionDep


async def get_grade_service(db: SessionDep) -> GradeService:
    return GradeService(db=db)


GradeServiceDep = Annotated[GradeService, Depends(get_grade_service)]

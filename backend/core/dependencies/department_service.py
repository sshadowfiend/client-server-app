from typing import Annotated

from fastapi import Depends

from src.services.department_service import DepartmentService

from .session import SessionDep


async def get_department_service(db: SessionDep) -> DepartmentService:
    return DepartmentService(db=db)


DepartmentServiceDep = Annotated[DepartmentService, Depends(get_department_service)]

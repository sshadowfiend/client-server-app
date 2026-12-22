import uuid
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from src.core.exceptions.domain_exceptions import DepartmentNotFound
from src.repositories import DepartmentRepository
from src.schemas import DepartmentResponse
from src.models import DepartmentORM


class DepartmentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._department_repo = DepartmentRepository(db=db)

    async def list(self) -> List[DepartmentResponse]:
        departments = await self._department_repo.list()
        return [DepartmentResponse.model_validate(d) for d in departments]

    async def get(self, id: uuid.UUID) -> DepartmentResponse:
        return await self._get_orm_by_id(id=id)

    async def _get_orm_by_id(self, id: uuid.UUID) -> DepartmentORM:
        department_orm = await self._department_repo.get(id=id)
        if department_orm is None:
            raise DepartmentNotFound()
        return department_orm

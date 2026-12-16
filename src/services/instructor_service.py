import uuid

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .utils import MutationResult

from src.core.infrastructure.exceptions.domain_exceptions import InstructorNotFound

from src.repositories import InstructorRepository
from src.models import InstructorORM
from src.schemas import (
    InstructorCreate,
    InstructorResponse,
    InstructorUpdate,
    InstructorEmploy
)


class InstructorService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._repo = InstructorRepository(db=db)

    async def employ(self, payload: InstructorEmploy) -> MutationResult[InstructorResponse]:
        create_schema = InstructorCreate(**payload.model_dump())
        instructor_orm = await self._repo.create(payload=create_schema)
        await self._db.commit()
        await self._db.refresh(instructor_orm)
        response = InstructorResponse.model_validate(instructor_orm)
        return MutationResult(
            response=response,
            affected_deps=[payload.department_id]
        )

    async def transfer(self):
        ...

    async def hire(self):
        ...

    async def get(self):
        ...

    async def list(self) -> List[InstructorResponse]:
        instructors_orm = await self._repo.list()
        return [InstructorResponse.model_validate(i) for i in instructors_orm]

    async def edit(self):
        ...

    async def _get_orm_by_id(self, id: uuid.UUID) -> InstructorORM:
        instructor_orm = await self._repo.get(id=id)
        if instructor_orm is None:
            raise InstructorNotFound()
        return instructor_orm

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.exceptions.domain_exceptions import GradeNotFound
from backend.models import GradeORM
from backend.repositories import GradeRepository
from backend.schemas import (
    GradeAssign,
    GradeCreate,
    GradeEdit,
    GradeResponse,
    GradeUpdate,
)


class GradeService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._grade_repo = GradeRepository(db=db)

    async def get(self, id: uuid.UUID) -> GradeResponse:
        grade_orm = await self._get_orm_by_id(id=id)
        return GradeResponse.model_validate(grade_orm)

    async def assign(self, payload: GradeAssign) -> GradeResponse:
        create_schema = GradeCreate(**payload.model_dump())
        grade_orm = await self._grade_repo.create(create_schema)
        await self._db.commit()
        await self._db.refresh(grade_orm)
        return GradeResponse.model_validate(grade_orm)

    async def edit(self, id: uuid.UUID, payload: GradeEdit) -> GradeResponse:
        grade_orm = await self._get_orm_by_id(id=id)
        update_schema = GradeUpdate(**payload.model_dump(exclude_unset=True))
        updated_grade_orm = await self._grade_repo.update(
            grade=grade_orm,
            payload=update_schema
        )
        await self._db.commit()
        return GradeResponse.model_validate(updated_grade_orm)

    async def delete(self, id: uuid.UUID) -> None:
        grade_orm = await self._get_orm_by_id(id=id)
        await self._grade_repo.delete(grade_orm)
        await self._db.commit()

    async def _get_orm_by_id(self, id: uuid.UUID) -> GradeORM:
        grade = await self._grade_repo.get(id=id)
        if grade is None:
            raise GradeNotFound()
        return grade

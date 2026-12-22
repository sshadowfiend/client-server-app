import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import GradeORM
from backend.schemas import GradeCreate, GradeUpdate


class GradeRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> GradeORM | None:
        return await self._db.get(GradeORM, id)

    async def create(self, payload: GradeCreate) -> GradeORM:
        grade = GradeORM(**payload.model_dump())
        self._db.add(grade)
        await self._db.flush()
        return grade

    async def update(self, grade: GradeORM, payload: GradeUpdate) -> GradeORM:
        payload_dict = payload.model_dump(exclude_unset=True)
        for key, value in payload_dict.items():
            setattr(grade, key, value)
        await self._db.flush()
        return grade

    async def delete(self, grade: GradeORM) -> None:
        await self._db.delete(grade)
        await self._db.flush()

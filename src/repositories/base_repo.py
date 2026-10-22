import uuid
from typing import Generic, TypeVar, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

T = TypeVar("T")


class BaseRepo(Generic[T]):
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_all(self) -> List[T]:
        all_entities = await self._db.execute(select(T))
        return all_entities.scalars().all()

    async def get_by_id(self, entity_id: uuid.UUID) -> Optional[Generic[T]]:
        entity = await self._db.execute(
            select(Generic[T]).where(Generic[T].id == entity_id)
        )
        return entity.scalars().one_or_none()

    async def create(self, payload: StudentCreate) -> StudentORM:
        new_student = StudentORM(**payload.model_dump())
        self._db.add(new_student)
        return new_student

    async def update(self, student_id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentORM]:
        student = await self.get_by_id(student_id=student_id)
        if student:
            for key, value in payload.model_dump().items():
                setattr(student, key, value)
            return student
        return None

    async def delete(self, student_id: uuid.UUID) -> Optional[dict]:
        student = await self.get_by_id(student_id=student_id)
        if student:
            await self._db.delete(student)
            return {"status": "success"}
        return None
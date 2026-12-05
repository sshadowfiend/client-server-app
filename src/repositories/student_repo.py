import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from src.models.student_orm import StudentORM
from src.schemas.student_schemas import (
    StudentCreate,
    StudentUpdate,
)


class StudentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> StudentORM | None:
        return await self._db.get(StudentORM, id)

    async def get_with_group(self, id: uuid.UUID) -> StudentORM | None:
        stmt = (
            select(StudentORM)
            .where(StudentORM.id == id)
            .options(joinedload(StudentORM.group))
        )
        student = await self._db.execute(stmt)
        return student.scalar_one_or_none()

    async def get_full(self, id: uuid.UUID) -> StudentORM:
        ...

    async def list(self) -> list[StudentORM]:
        students = await self._db.execute(select(StudentORM))
        return students.scalars().all()

    async def create(self, payload: StudentCreate) -> StudentORM:
        student = StudentORM(**payload.model_dump())
        self._db.add(student)
        await self._db.flush()
        return student

    async def update(self, student: StudentORM, payload: StudentUpdate) -> StudentORM:
        payload_dict = payload.model_dump(exclude_unset=True)
        for key, value in payload_dict.items():
            setattr(student, key, value)
        await self._db.flush()
        return student

    async def delete(self, student: StudentORM) -> None:
        await self._db.delete(student)
        await self._db.flush()

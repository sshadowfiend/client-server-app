import uuid
from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.schemas.student_schema import StudentResponse, StudentCreate, StudentUpdate
from src.models.student_orm import StudentORM


class StudentRepo:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_all(self) -> List[StudentORM]:
        all_students = await self._db.execute(select(StudentORM))
        return all_students.scalars().all()

    async def get_by_id(self, student_id: uuid.UUID) -> StudentORM:
        result = await self._db.execute(
            select(StudentORM).where(StudentORM.student_id == student_id)
        )
        return result.scalars().one_or_none()

    async def create(self, payload: StudentCreate) -> StudentORM:
        new_student = StudentORM(**payload.model_dump())
        self._db.add(new_student)
        return new_student

    async def update(self, student_id: uuid.UUID, payload: StudentUpdate) -> StudentORM:
        ...

    async def delete(self, student_id: uuid.UUID) -> None:
        ...
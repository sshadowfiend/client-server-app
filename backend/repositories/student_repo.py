import uuid
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.student_orm import StudentORM
from src.schemas.student_schemas import StudentCreate, StudentUpdate


class StudentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> StudentORM | None:
        return await self._db.get(StudentORM, id)

    async def get_with_grades(self, id: uuid.UUID) -> StudentORM | None:
        return await self._db.get(StudentORM, id,
            options=[
                selectinload(StudentORM.grades)
            ]
        )

    async def list(self, department_id: uuid.UUID | None = None, group_id: uuid.UUID | None = None) -> List[StudentORM]:
        stmt = select(StudentORM)
        if department_id is not None:
            stmt = stmt.where(StudentORM.department_id == department_id)
        if group_id is not None:
            stmt = stmt.where(StudentORM.group_id == group_id)
        students = await self._db.execute(stmt)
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

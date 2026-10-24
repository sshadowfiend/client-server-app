import uuid
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.student_schemas import StudentResponse, StudentCreate, StudentUpdate
from src.models.student_orm import StudentORM


class StudentRepo:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_all(self) -> List[StudentORM]:
        all_students = await self._db.execute(select(StudentORM))
        return all_students.scalars().all()

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentORM]:
        return await self._db.get(StudentORM, id)

    async def create(self, payload: StudentCreate) -> StudentORM:
        new_student = StudentORM(**payload.model_dump())
        self._db.add(new_student)
        return new_student

    async def update(self, id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentORM]:
        student = await self.get_by_id(id=id)
        if student:
            for key, value in payload.model_dump().items():
                setattr(student, key, value)
            return student
        return None

    async def delete(self, id: uuid.UUID) -> Optional[dict]:
        student = await self.get_by_id(id=id)
        if student:
            await self._db.delete(student)
            return {"status": "success"}
        return None

import uuid
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.student_schema import StudentCreate, StudentUpdate, StudentResponse
from src.core.database import get_db
from src.repositories.student_repo import StudentRepo


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._repo = StudentRepo(db=db)

    async def get_all(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._repo.get_all()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, student_id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._repo.get_by_id(student_id=student_id)
        return StudentResponse.model_validate(student)

    async def create(self, payload: StudentCreate) -> Optional[StudentResponse]:
        new_student = await self._repo.create(payload=payload)
        await self._db.commit()
        await self._db.refresh(new_student)
        return StudentResponse.model_validate(new_student)

    async def update(self, student_id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentResponse]:
        ...

    async def delete(self, student_id: uuid.UUID) -> None:
        ...
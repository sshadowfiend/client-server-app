import uuid
from typing import List, Optional

from fastapi import HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.student_schemas import StudentCreate, StudentUpdate, StudentResponse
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
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
        return StudentResponse.model_validate(student)

    async def create(self, payload: StudentCreate) -> Optional[StudentResponse]:
        new_student = await self._repo.create(payload=payload)
        self._db.add(new_student)
        await self._db.commit()
        await self._db.refresh(new_student)
        print(new_student)
        return StudentResponse.model_validate(new_student)

    async def update(self, student_id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentResponse]:
        updated_student = await self._repo.update(student_id=student_id, payload=payload)
        if updated_student:
            await self._db.commit()
            await self._db.refresh(updated_student)
            return StudentResponse.model_validate(updated_student)
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    async def delete(self, student_id: uuid.UUID) -> Optional[dict]:
        result = await self._repo.delete(student_id=student_id)
        if result:
            return result
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
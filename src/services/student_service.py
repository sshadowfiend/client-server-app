import uuid
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.student_schemas import StudentCreate, StudentUpdate, StudentResponse
from src.repositories.student_repo import StudentRepository


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._repo = StudentRepository(db=db)

    async def list(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        return StudentResponse.model_validate(student)

    async def create(self, payload: StudentCreate) -> StudentResponse:
        student = await self._repo.create(payload=payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def update(self, id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentResponse]:
        student = await self._repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._repo.update(student, payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def delete(self, id: uuid.UUID) -> None:
        student = await self._repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._repo.delete(student)
        await self._db.commit()


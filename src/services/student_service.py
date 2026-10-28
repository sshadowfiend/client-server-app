import uuid
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.student_schemas import StudentCreate, StudentUpdate, StudentResponse
from src.repositories import StudentRepository, GroupRepository


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._group_repo = GroupRepository(db=db)

    async def enroll(self):
        groups = await self._group_repo.list()
        if len(groups) == 0:
            ...

    async def list(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._student_repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        return StudentResponse.model_validate(student)

    async def create(self, payload: StudentCreate) -> StudentResponse:
        student = await self._student_repo.create(payload=payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def update(self, id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._student_repo.update(student, payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def delete(self, id: uuid.UUID) -> None:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._student_repo.delete(student)
        await self._db.commit()


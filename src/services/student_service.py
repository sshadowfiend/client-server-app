import uuid
from typing import List, Optional
from fastapi import HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas import StudentCreate, StudentUpdate, StudentResponse, StudentEnroll, GroupCreate
from src.repositories import StudentRepository, GroupRepository, DepartmentRepository


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._group_repo = GroupRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> StudentResponse:

        department_id = await self._department_repo.get_id_by_name(payload.department_name)
        if department_id is None:
            raise ValueError(f"Department {payload.department_name} does not exist")

        count_instructors = await self._department_repo.count_instructors(department_id)
        if count_instructors == 0:
            raise ValueError(f"No instructors on department {payload.department_name}")

        create_schema = StudentCreate(
            **payload.model_dump(exclude={"department_name", "group_id"}),
            department_id=department_id
        )

        student_orm = await self._student_repo.create(payload=create_schema)
        await self._db.commit()
        return StudentResponse.model_validate(student_orm)

    async def list(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._student_repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            # Изменить HTTP Exception на кастомный Exception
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


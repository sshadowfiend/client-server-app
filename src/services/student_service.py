import uuid
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas import StudentCreate, StudentUpdate, StudentResponse, StudentEnroll, StudentTransfer
from src.repositories import StudentRepository, GroupRepository, DepartmentRepository


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._group_repo = GroupRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> StudentResponse:
        department_id = await self._resolve_target_department(
            department_name=payload.department_name
        )
        create_schema = StudentCreate(
            **payload.model_dump(exclude={"department_name", "group_id"}),
            department_id=department_id
        )
        student_orm = await self._student_repo.create(payload=create_schema)
        await self._db.commit()
        return StudentResponse.model_validate(student_orm)

    async def transfer(self, payload: StudentTransfer, student_id: uuid.UUID) -> StudentResponse:

        new_department_id = await self._resolve_target_department(
            department_name=payload.department_name
        )
        student = await self._student_repo.get(id=student_id)

        # Todo: подумать как менять enroll_date при переводе
        updated_student = await self._student_repo.update(
            student=student,
            payload=StudentUpdate(
                department_id=new_department_id,
                group_id=None
            )
        )
        await self._db.commit()
        return StudentResponse.model_validate(updated_student)

    async def _resolve_target_department(self, department_name: str) -> uuid.UUID:
        department_id = await self._department_repo.get_id_by_name(department_name)
        if department_id is None:
            raise ValueError(f"Department {department_name} does not exist")

        count_instructors = await self._department_repo.count_instructors(department_id)
        if count_instructors == 0:
            raise ValueError(f"No instructors on department {department_name}")

        return department_id

    async def list(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._student_repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise ValueError(f"Student with id {id} not found")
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


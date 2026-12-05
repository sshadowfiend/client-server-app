import datetime
import uuid
from dataclasses import dataclass, field

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import StudentORM
from src.repositories import DepartmentRepository, StudentRepository
from src.schemas import (
    StudentCreate,
    StudentEnroll,
    StudentResponse,
    StudentTransfer,
    StudentUpdate,
)


@dataclass
class MutationResult:
    response: StudentResponse | None = None
    affected_deps: list[uuid.UUID] = field(default_factory=list)


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> MutationResult:
        department_id = await self._resolve_target_department(
            department_name=payload.department_name
        )
        create_schema = StudentCreate(
            **payload.model_dump(exclude={"department_name", "group_id"}),
            department_id=department_id
        )
        student_orm = await self._student_repo.create(payload=create_schema)
        await self._db.commit()
        await self._db.refresh(student_orm)
        response = StudentResponse.model_validate(student_orm)
        return MutationResult(
            response=response,
            affected_deps=[department_id]
        )

    async def transfer(self, payload: StudentTransfer, id: uuid.UUID) -> MutationResult:
        student = await self._get_orm_by_id(id=id)
        old_department_id = student.department_id
        new_department_id = await self._resolve_target_department(
            department_name=payload.department_name
        )
        if new_department_id == old_department_id:
            raise ValueError("You can not transfer student to the same department")
        updated_student_orm = await self._student_repo.update(
            student=student,
            payload=StudentUpdate(
                department_id=new_department_id,
                group_id=None,
                enroll_date=datetime.date.today()
            )
        )
        await self._db.commit()
        response = StudentResponse.model_validate(updated_student_orm)
        return MutationResult(
            response=response,
            affected_deps=[old_department_id, new_department_id]
        )

    async def expel(self, id: uuid.UUID) -> MutationResult:
        student = await self._get_orm_by_id(id=id)
        department_id = student.department_id
        await self._student_repo.delete(student=student)
        await self._db.commit()
        return MutationResult(
            affected_deps=[department_id]
        )

    async def get(self, id: uuid.UUID) -> StudentResponse:
        student = await self._get_orm_by_id(id=id)
        return StudentResponse.model_validate(student)

    async def _resolve_target_department(self, department_name: str) -> uuid.UUID:
        department_id = await self._department_repo.get_id_by_name(department_name)
        if department_id is None:
            raise ValueError(f"Department {department_name} does not exist")
        count_instructors = await self._department_repo.count_instructors(department_id)
        if count_instructors == 0:
            raise ValueError(f"No instructors on department {department_name}")
        return department_id

    async def _get_orm_by_id(self, id: uuid.UUID) -> StudentORM | None:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise ValueError(f"Student with id {id} not found")
        return student

    async def list(self) -> list[StudentResponse | None]:
        all_students_orm = await self._student_repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def update(self, id: uuid.UUID, payload: StudentUpdate) -> StudentResponse | None:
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


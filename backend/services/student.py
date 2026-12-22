import datetime
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.exceptions.domain_exceptions import (
    InstructorsAbsent,
    SameDepartmentTransfer,
    StudentNotFound,
)
from backend.models import StudentORM
from backend.repositories import DepartmentRepository, StudentRepository
from backend.schemas import (
    StudentCreate,
    StudentEdit,
    StudentEnroll,
    StudentResponse,
    StudentUpdate,
    StudentWithGrades,
)

from .utils import MutationResult


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> MutationResult[StudentResponse]:
        await self._check_instructors_count(payload.department_id)
        create_schema = StudentCreate(**payload.model_dump())
        student_orm = await self._student_repo.create(payload=create_schema)
        await self._db.commit()
        await self._db.refresh(student_orm)
        response = StudentResponse.model_validate(student_orm)
        return MutationResult(
            response=response,
            affected_deps=[payload.department_id]
        )

    async def transfer(self, id: uuid.UUID, new_department_id: uuid.UUID) -> MutationResult[StudentResponse]:
        student_orm = await self._get_orm_by_id(id=id)
        old_department_id = student_orm.department_id
        if new_department_id == old_department_id:
            raise SameDepartmentTransfer()
        await self._check_instructors_count(new_department_id)
        updated_student_orm = await self._student_repo.update(
            student=student_orm,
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

    async def expel(self, id: uuid.UUID) -> MutationResult[StudentResponse]:
        student_orm = await self._get_orm_by_id(id=id)
        department_id = student_orm.department_id
        await self._student_repo.delete(student=student_orm)
        await self._db.commit()
        return MutationResult(
            response=None,
            affected_deps=[department_id]
        )

    async def get(self, id: uuid.UUID) -> StudentResponse:
        student_orm = await self._get_orm_by_id(id=id)
        return StudentResponse.model_validate(student_orm)

    async def get_with_grades(self, id: uuid.UUID) -> StudentWithGrades:
        student = await self._student_repo.get_with_grades(id=id)
        if student is None:
            raise StudentNotFound()
        return StudentWithGrades.model_validate(student)

    async def list(
            self,
            department_id: uuid.UUID | None = None,
            group_id: uuid.UUID | None = None
    ) -> list[StudentResponse]:
        students_orm = await self._student_repo.list(
            department_id=department_id,
            group_id=group_id
        )
        return [StudentResponse.model_validate(s) for s in students_orm]

    async def edit(self, id: uuid.UUID, payload: StudentEdit) -> StudentResponse:
        student_orm = await self._get_orm_by_id(id=id)
        update_schema = StudentUpdate(**payload.model_dump(exclude_unset=True))
        updated_student_orm = await self._student_repo.update(
            student=student_orm,
            payload=update_schema
        )
        await self._db.commit()
        return StudentResponse.model_validate(updated_student_orm)

    async def _check_instructors_count(self, department_id: uuid.UUID) -> None:
        count_instructors = await self._department_repo.count_instructors(department_id)
        if count_instructors == 0:
            raise InstructorsAbsent()

    async def _get_orm_by_id(self, id: uuid.UUID) -> StudentORM:
        student_orm = await self._student_repo.get(id=id)
        if student_orm is None:
            raise StudentNotFound()
        return student_orm

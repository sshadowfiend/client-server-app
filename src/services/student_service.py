import datetime
import uuid
from dataclasses import dataclass, field
from typing import List


from sqlalchemy.ext.asyncio import AsyncSession

from src.models import StudentORM
from src.repositories import DepartmentRepository, StudentRepository, GroupRepository
from src.schemas import (
    StudentCreate,
    StudentEnroll,
    StudentResponse,
    StudentTransfer,
    StudentUpdate,
    StudentEdit,
    StudentFilters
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
        self._group_repo = GroupRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> MutationResult:
        department_id = await self._resolve_dep_name_to_id(
            department_name=payload.department_name
        )
        await self._check_instructors_count(department_id)
        create_schema = StudentCreate(
            **payload.model_dump(exclude={"department_name"}),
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
        student_orm = await self._get_orm_by_id(id=id)
        old_department_id = student_orm.department_id
        new_department_id = await self._resolve_dep_name_to_id(
            department_name=payload.department_name
        )
        await self._check_instructors_count(new_department_id)
        if new_department_id == old_department_id:
            raise ValueError("You can not transfer student to the same department")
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

    async def expel(self, id: uuid.UUID) -> MutationResult:
        student_orm = await self._get_orm_by_id(id=id)
        department_id = student_orm.department_id
        await self._student_repo.delete(student=student_orm)
        await self._db.commit()
        return MutationResult(
            affected_deps=[department_id]
        )

    async def get(self, id: uuid.UUID) -> StudentResponse:
        student_orm = await self._get_orm_by_id(id=id)
        return StudentResponse.model_validate(student_orm)

    async def list(self, department_name: str, group_name: str) -> List[StudentResponse]:
        filters_for_repo = dict()
        if department_name is not None:
            department_id = self._resolve_dep_name_to_id(department_name)
            filters_for_repo["department_id"] = department_id
        if group_name is not None:
            group_id = self._resolve_group_name_to_id(group_name)
            filters_for_repo["group_id"] = group_id
        students_orm = await self._student_repo.list(**filters_for_repo)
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

    async def _resolve_dep_name_to_id(self, department_name: str) -> uuid.UUID:
        department_id = await self._department_repo.get_id_by_name(department_name)
        if department_id is None:
            raise ValueError(f"Department {department_name} does not exist")
        return department_id

    async def _check_instructors_count(self, department_id: uuid.UUID) -> None:
        count_instructors = await self._department_repo.count_instructors(department_id)
        if count_instructors == 0:
            raise ValueError(f"No instructors on department {department_id}")

    async def _resolve_group_name_to_id(self, group_name: str) -> uuid.UUID:
        group_id = await self._group_repo.get_id_by_name(group_name)
        if group_id is None:
            raise ValueError(f"Group {group_name} does not exist")
        return group_id

    async def _get_orm_by_id(self, id: uuid.UUID) -> StudentORM | None:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise ValueError(f"Student with id {id} not found")
        return student

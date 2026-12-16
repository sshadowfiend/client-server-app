import datetime
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.infrastructure.exceptions.domain_exceptions import (
    InstructorNotFound,
    LastInstructor,
    SameDepartmentTransfer,
)
from src.models import InstructorORM
from src.repositories import DepartmentRepository, InstructorRepository
from src.schemas import (
    InstructorCreate,
    InstructorEdit,
    InstructorEmploy,
    InstructorResponse,
    InstructorUpdate,
)

from .utils import MutationResult


class InstructorService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._instructor_repo = InstructorRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def employ(self, payload: InstructorEmploy) -> MutationResult[InstructorResponse]:
        create_schema = InstructorCreate(**payload.model_dump())
        instructor_orm = await self._instructor_repo.create(payload=create_schema)
        await self._db.commit()
        await self._db.refresh(instructor_orm)
        response = InstructorResponse.model_validate(instructor_orm)
        return MutationResult(
            response=response,
            affected_deps=[payload.department_id]
        )

    async def transfer(self, id: uuid.UUID, new_department_id: uuid.UUID) -> MutationResult[InstructorResponse]:
        instructor_orm = await self._get_orm_by_id(id=id)
        old_department_id = instructor_orm.department_id
        if new_department_id == old_department_id:
            raise SameDepartmentTransfer()
        await self._check_last_instructor(department_id=old_department_id)
        updated_instructor_orm = await self._instructor_repo.update(
            instructor=instructor_orm,
            payload=InstructorUpdate(
                department_id=new_department_id,
                employ_date=datetime.date.today()
            )
        )
        await self._db.commit()
        response = InstructorResponse.model_validate(updated_instructor_orm)
        return MutationResult(
            response=response,
            affected_deps=[old_department_id, new_department_id]
        )

    async def hire(self, id: uuid.UUID) -> MutationResult[InstructorResponse]:
        instructor_orm = await self._get_orm_by_id(id=id)
        department_id = instructor_orm.department_id
        await self._check_last_instructor(department_id=department_id)
        await self._instructor_repo.delete(instructor_orm)
        await self._db.commit()
        return MutationResult(
            response=None,
            affected_deps=[department_id]
        )

    async def get(self, id: uuid.UUID) -> InstructorResponse:
        instructor_orm = await self._get_orm_by_id(id=id)
        return InstructorResponse.model_validate(instructor_orm)

    async def list(self, department_id: uuid.UUID | None = None) -> list[InstructorResponse]:
        instructors_orm = await self._instructor_repo.list(department_id=department_id)
        return [InstructorResponse.model_validate(i) for i in instructors_orm]

    async def edit(self, id: uuid.UUID, payload: InstructorEdit) -> InstructorResponse:
        instructor_orm = await self._get_orm_by_id(id=id)
        update_schema = InstructorUpdate(**payload.model_dump(exclude_unset=True))
        updated_instructor_orm = await self._instructor_repo.update(
            instructor=instructor_orm,
            payload=update_schema
        )
        await self._db.commit()
        return InstructorResponse.model_validate(updated_instructor_orm)

    async def _get_orm_by_id(self, id: uuid.UUID) -> InstructorORM:
        instructor_orm = await self._instructor_repo.get(id=id)
        if instructor_orm is None:
            raise InstructorNotFound()
        return instructor_orm

    async def _check_last_instructor(self, department_id: uuid.UUID) -> None:
        count_students_on_dep = await self._department_repo.count_students(id=department_id)
        count_instructors_on_dep = await self._department_repo.count_instructors(id=department_id)
        if count_instructors_on_dep == 1 and count_students_on_dep != 0:
            raise LastInstructor()



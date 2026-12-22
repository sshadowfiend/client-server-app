import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import InstructorORM
from backend.schemas import InstructorCreate, InstructorUpdate


class InstructorRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> InstructorORM | None:
        return await self._db.get(InstructorORM, id)

    async def list(self, department_id: uuid.UUID | None = None) -> list[InstructorORM]:
        stmt = select(InstructorORM)
        if department_id is not None:
            stmt = stmt.where(InstructorORM.department_id == department_id)
        instructors = await self._db.execute(stmt)
        return instructors.scalars().all()

    async def create(self, payload: InstructorCreate) -> InstructorORM:
        instructor = InstructorORM(**payload.model_dump())
        self._db.add(instructor)
        await self._db.flush()
        return instructor

    async def update(self, instructor: InstructorORM, payload: InstructorUpdate) -> InstructorORM:
        payload_dict = payload.model_dump(exclude_unset=True)
        for key, value in payload_dict.items():
            setattr(instructor, key, value)
        await self._db.flush()
        return instructor

    async def delete(self, instructor: InstructorORM) -> None:
        await self._db.delete(instructor)
        await self._db.flush()

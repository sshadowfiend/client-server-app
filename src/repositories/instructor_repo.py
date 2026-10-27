import uuid
from typing import TYPE_CHECKING, Optional, List
from sqlalchemy import select
from src.models import InstructorORM


if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession
    from src.schemas import InstructorCreate, InstructorUpdate


class InstructorRepository:
    def __init__(self, db: "AsyncSession") -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> Optional[InstructorORM]:
        return await self._db.get(InstructorORM, id)

    async def list(self) -> List[InstructorORM]:
        instructors = await self._db.execute(select(InstructorORM))
        return instructors.scalars().all()

    async def create(self, payload: "InstructorCreate") -> InstructorORM:
        instructor = InstructorORM(**payload.model_dump())
        self._db.add(instructor)
        await self._db.flush()
        return instructor

    async def update(self, instructor: InstructorORM, payload: "InstructorUpdate") -> InstructorORM:
        payload_dict = payload.model_dump(exclude_unset=True)
        for key, value in payload_dict.items():
            setattr(instructor, key, value)
        await self._db.flush()
        return instructor

    async def delete(self, instructor: InstructorORM) -> None:
        await self._db.delete(instructor)
        await self._db.flush()


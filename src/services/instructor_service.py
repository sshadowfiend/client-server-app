import uuid
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from src.repositories import InstructorRepository
from src.schemas import (
    InstructorCreate,
    InstructorUpdate,
    InstructorResponse,
    InstructorFullResponse
)


class InstructorService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._repo = InstructorRepository(db=db)

    async def get_by_id(self, id: uuid.UUID) -> Optional[InstructorResponse]:
        instructor = await self._repo.get(id=id)
        if instructor is not None:
            return InstructorResponse.model_validate(instructor)
        return None

    async def list(self) -> List[InstructorResponse]:
        instructors_orm = await self._repo.list()
        return [InstructorResponse.model_validate(i) for i in instructors_orm]

    async def create(self, payload: InstructorCreate) -> InstructorResponse:
        instructor_orm = await self._repo.create(payload=payload)
        await self._db.commit()
        return InstructorResponse.model_validate(instructor_orm)

    async def update(self, id: uuid.UUID, payload: InstructorUpdate) -> Optional[InstructorResponse]:
        instructor_orm = await self._repo.get(id=id)
        if instructor_orm is not None:
            updated_instructor_orm = await self._repo.update(instructor_orm, payload=payload)
            await self._db.commit()
            return InstructorResponse.model_validate(updated_instructor_orm)
        return None

    async def delete(self, id: uuid.UUID) -> None:
        instructor_orm = await self._repo.get(id=id)
        if instructor_orm is not None:
            await self._repo.delete(instructor_orm)
            await self._db.commit()

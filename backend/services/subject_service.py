import uuid
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories import SubjectRepository
from src.models import SubjectORM
from src.schemas import SubjectResponse
from src.core.exceptions.domain_exceptions import SubjectNotFound


class SubjectService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._group_repo = SubjectRepository(db=db)

    async def list(self) -> List[SubjectResponse]:
        groups_orm = await self._group_repo.list()
        return [SubjectResponse.model_validate(g) for g in groups_orm]

    async def get(self, id: uuid.UUID) -> SubjectResponse:
        return await self._get_orm_by_id(id=id)

    async def _get_orm_by_id(self, id: uuid.UUID) -> SubjectORM:
        group_orm = await self._group_repo.get(id=id)
        if group_orm is None:
            raise SubjectNotFound()
        return group_orm

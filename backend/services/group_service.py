import uuid
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories import GroupRepository
from src.models import GroupORM
from src.schemas import GroupResponse
from src.core.exceptions.domain_exceptions import GroupNotFound


class GroupService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._group_repo = GroupRepository(db=db)

    async def list(self) -> List[GroupResponse]:
        groups_orm = await self._group_repo.list()
        return [GroupResponse.model_validate(g) for g in groups_orm]

    async def get(self, id: uuid.UUID) -> GroupResponse:
        return await self._get_orm_by_id(id=id)

    async def _get_orm_by_id(self, id: uuid.UUID) -> GroupORM:
        group_orm = await self._group_repo.get(id=id)
        if group_orm is None:
            raise GroupNotFound()
        return group_orm

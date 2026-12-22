import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.exceptions.domain_exceptions import GroupNotFound
from backend.models import GroupORM
from backend.repositories import GroupRepository
from backend.schemas import GroupResponse


class GroupService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._group_repo = GroupRepository(db=db)

    async def list(self) -> list[GroupResponse]:
        groups_orm = await self._group_repo.list()
        return [GroupResponse.model_validate(g) for g in groups_orm]

    async def get(self, id: uuid.UUID) -> GroupResponse:
        return await self._get_orm_by_id(id=id)

    async def _get_orm_by_id(self, id: uuid.UUID) -> GroupORM:
        group_orm = await self._group_repo.get(id=id)
        if group_orm is None:
            raise GroupNotFound()
        return group_orm

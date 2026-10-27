import uuid
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas import GroupUpdate, GroupCreate, GroupResponse
from src.repositories import GroupRepository


class GroupService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._repo = GroupRepository(db=db)

    async def get(self, id: uuid.UUID) -> Optional[GroupResponse]:
        group_orm = await self._repo.get(id=id)
        if group_orm is not None:
            return GroupResponse.model_validate(group_orm)
        return None

    async def list(self) -> List[GroupResponse]:
        groups_orm = await self._repo.list()
        return [GroupResponse.model_validate(g) for g in groups_orm]

    async def create(self, payload: GroupCreate) -> GroupResponse:
        group_orm = await self._repo.create(payload=payload)
        await self._db.commit()
        return GroupResponse.model_validate(group_orm)

    async def update(self, id: uuid.UUID, payload: GroupUpdate) -> Optional[GroupResponse]:
        group_orm = await self._repo.get(id=id)
        if group_orm is not None:
            updated_group_orm = await self._repo.update(group_orm, payload=payload)
            await self._db.commit()
            return GroupResponse.model_validate(updated_group_orm)
        return None

    async def delete(self, id: uuid.UUID) -> None:
        group_orm = await self._repo.get(id=id)
        if group_orm is not None:
            await self._repo.delete(group_orm)
            await self._db.commit()

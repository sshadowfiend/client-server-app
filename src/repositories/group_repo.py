import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import GroupORM
from src.schemas import GroupCreate, GroupUpdate


class GroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> GroupORM | None:
        return await self._db.get(GroupORM, id)

    async def list(self) -> list[GroupORM]:
        groups = await self._db.execute(select(GroupORM))
        return groups.scalars().all()

    async def create(self, payload: GroupCreate) -> GroupORM:
        ...

    async def update(self, group: GroupORM, payload: GroupUpdate) -> GroupORM:
        group_dict = payload.model_dump(exclude_unset=True)
        for key, value in group_dict.items():
            setattr(group, key, value)
        await self._db.flush()
        return group

    async def delete(self, group: GroupORM) -> None:
        await self._db.delete(group)
        await self._db.flush()

import uuid
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models import GroupORM
from src.schemas import GroupCreate, GroupUpdate


class GroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> Optional[GroupORM]:
        return await self._db.get(GroupORM, id)

    async def list(self) -> List[GroupORM]:
        groups = await self._db.execute(select(GroupORM))
        return groups.scalars().all()

    async def create(self, payload: GroupCreate) -> GroupORM:
        group = GroupORM(**payload.model_dump())
        self._db.add(group)
        await self._db.flush()
        return group

    async def update(self, group: GroupORM, payload: GroupUpdate) -> GroupORM:
        group_dict = payload.model_dump(exclude_unset=True)
        for key, value in group_dict.items():
            setattr(group, key, value)
        await self._db.flush()
        return group

    async def delete(self, group: GroupORM) -> None:
        await self._db.delete(group)
        await self._db.flush()

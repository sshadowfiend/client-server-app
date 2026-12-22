import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import GroupORM


class GroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> GroupORM | None:
        return await self._db.get(GroupORM, id)

    async def list(self) -> list[GroupORM]:
        groups = await self._db.execute(select(GroupORM))
        return groups.scalars().all()

import uuid

from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import GroupORM



class GroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> GroupORM | None:
        return await self._db.get(GroupORM, id)

    async def list(self) -> List[GroupORM]:
        groups = await self._db.execute(select(GroupORM))
        return groups.scalars().all()

    async def get_id_by_name(self, name) -> uuid.UUID | None:
        stmt = (
            select(GroupORM.id).
            where(GroupORM.name == name)
        )
        query_result = await self._db.execute(stmt)
        department_id = query_result.scalar_one_or_none()
        return department_id

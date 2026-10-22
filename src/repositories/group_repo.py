from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.group_orm import GroupORM
from sqlalchemy import select


class GroupRepo:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_all(self) -> List[GroupORM]:
        groups = await self._db.execute(select)
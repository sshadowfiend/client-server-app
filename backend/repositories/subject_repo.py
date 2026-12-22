import uuid
from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models import SubjectORM


class SubjectRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get(self, id: uuid.UUID) -> SubjectORM | None:
        return await self._db.get(SubjectORM, id)

    async def list(self) -> List[SubjectORM]:
        groups = await self._db.execute(select(SubjectORM))
        return groups.scalars().all()

import uuid
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models import DepartmentORM


class DepartmentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_id_by_name(self, name) -> Optional[uuid.UUID]:
        stmt = (
            select(DepartmentORM.id).
            where(DepartmentORM.name == name)
        )
        query_result = await self._db.execute(stmt)
        department_id = query_result.scalar_one_or_none()
        return department_id

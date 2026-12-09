import uuid
from typing import List

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.models import DepartmentORM, InstructorORM


class DepartmentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def get_id_by_name(self, name) -> uuid.UUID | None:
        stmt = (
            select(DepartmentORM.id).
            where(DepartmentORM.name == name)
        )
        query_result = await self._db.execute(stmt)
        department_id = query_result.scalar_one_or_none()
        return department_id

    async def count_instructors(self, id: uuid.UUID) -> int:
        stmt = (
            select(func.count(InstructorORM.id))
            .where(InstructorORM.department_id == id)
        )
        result = await self._db.execute(stmt)
        return result.scalar_one()

    async def list(self) -> List[DepartmentORM]:
        departments = await self._db.execute(select(DepartmentORM))
        return departments.all()

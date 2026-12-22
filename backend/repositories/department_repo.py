import uuid
from typing import List

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import DepartmentORM, InstructorORM, StudentORM


class DepartmentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def list(self) -> List[DepartmentORM]:
        departments = await self._db.execute(select(DepartmentORM))
        return departments.scalars().all()

    async def get(self, id: uuid.UUID) -> DepartmentORM | None:
        return await self._db.get(DepartmentORM, id)

    async def count_instructors(self, id: uuid.UUID) -> int:
        stmt = (
            select(func.count(InstructorORM.id))
            .where(InstructorORM.department_id == id)
        )
        result = await self._db.execute(stmt)
        return result.scalar_one()

    async def count_students(self, id: uuid.UUID) -> int:
        stmt = (
            select(func.count(StudentORM.id))
            .where(StudentORM.department_id == id)
        )
        result = await self._db.execute(stmt)
        return result.scalar_one()

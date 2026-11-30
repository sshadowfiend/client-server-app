import uuid
from typing import Optional
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from models import InstructorORM
from src.models import DepartmentORM


class DepartmentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def exists(self, id: uuid.UUID) -> bool:
        stmt = select(DepartmentORM).where(DepartmentORM.id == id)
        query_result = await self._db.execute(stmt)
        return bool(query_result.scalar_one_or_none())

    async def get_id_by_name(self, name) -> Optional[uuid.UUID]:
        stmt = (
            select(DepartmentORM.id).
            where(DepartmentORM.name == name)
        )
        query_result = await self._db.execute(stmt)
        department_id = query_result.scalar_one_or_none()
        return department_id

    async def get_with_instructors(self, id: uuid.UUID) -> Optional[DepartmentORM]:
        stmt = (
            select(DepartmentORM).
            where(DepartmentORM.id == id).
            options(selectinload(DepartmentORM.instructors))
        )
        query_result = await self._db.execute(stmt)
        return query_result.scalar_one_or_none()

    async def count_instructors(self, id: uuid.UUID) -> int:
        stmt = (
            select(func.count(InstructorORM.id))
            .where(InstructorORM.department_id == id)
        )
        result = await self._db.execute(stmt)
        return result.scalar_one()

    async def get_data_for_balance(self, id: uuid.UUID) -> Optional[DepartmentORM]:
        stmt = (
            select(DepartmentORM).
            where(DepartmentORM.id == id).
            options(
                selectinload(DepartmentORM.instructors),
                selectinload(DepartmentORM.students)
            )
        )
        query_result = await self._db.execute(stmt)
        return query_result.scalar_one_or_none()
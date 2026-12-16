import asyncio

from sqlalchemy import select

from src.core.infrastructure.database.session import SessionLocal
from src.models import DepartmentORM, SubjectORM

departments = [
    {"name": "ikss"},
    {"name": "bts"},
    {"name": "itp"}
]
subjects = [
    {"name": "Математика", "department_name": "ikss"},
    {"name": "Программирование", "department_name": "ikss"},
    {"name": "Физика", "department_name": "bts"},
    {"name": "История", "department_name": "bts"},
    {"name": "Английский язык", "department_name": "itp"}
]

async def seed():
    async with SessionLocal() as db:

        for dep in departments:
            exists = await db.scalar(
                select(DepartmentORM)
                .where(DepartmentORM.name == dep["name"])
            )
            if exists is None:
                department_orm = DepartmentORM(**dep)
                db.add(department_orm)
                await db.flush()
                dep["id"] = department_orm.id


        for sub in subjects:
            exists = await db.scalar(
                select(SubjectORM)
                .where(SubjectORM.name == sub["name"])
            )
            if not exists:
                department_id = next(dep["id"] for dep in departments if dep["name"] == sub["department_name"])
                subject_orm = SubjectORM(
                    name=sub["name"],
                    department_id=department_id
                )
                db.add(subject_orm)
                await db.flush()

        await db.commit()


if __name__ == "__main__":
    asyncio.run(seed())

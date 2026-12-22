import asyncio

from sqlalchemy import select

from backend.core.infrastructure.database.session import SessionLocal
from backend.models import DepartmentORM, SubjectORM

departments = [
    {
        "name": "МАТ",
        "subjects": [
            "Математический анализ",
            "Линейная алгебра",
            "Теория вероятностей",
            "Численные методы",
            "Алгоритмы и структуры данных"
        ]
    },
    {
        "name": "ФИЗ",
        "subjects": [
            "Математический анализ",
            "Общая физика",
            "Термодинамика",
            "Электродинамика",
            "Концепции современного естествознания"
        ]
    },
    {
        "name": "ГУМ",
        "subjects": [
            "История",
            "Философия",
            "Иностранный язык",
            "Социология",
            "Экономика"
        ]
    }
]

async def seed():
    async with SessionLocal() as db:

        for dep in departments:
            exists = await db.scalar(
                select(DepartmentORM)
                .where(DepartmentORM.name == dep["name"])
            )
            if exists is None:
                department_orm = DepartmentORM(name=dep["name"])
                db.add(department_orm)
                await db.flush()
                dep["id"] = department_orm.id

            for sub_name in dep["subjects"]:
                exists = await db.scalar(
                    select(SubjectORM)
                    .where(SubjectORM.name == sub_name)
                )
                if not exists:
                    subject_orm = SubjectORM(
                        name=sub_name,
                        department_id=dep["id"]
                    )
                    db.add(subject_orm)
                    await db.flush()

        await db.commit()


if __name__ == "__main__":
    asyncio.run(seed())

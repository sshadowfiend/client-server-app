import asyncio
import datetime
from uuid import UUID

from sqlalchemy import select
from src.models.group_orm import GroupORM
from src.models.student_orm import StudentORM
from src.core.database import init_db, get_db


async def main():
    await init_db()

    async for db in get_db():

        group1 = GroupORM(name="group1")
        group2 = GroupORM(name="group2")

        db.add_all([group1, group2])
        await db.commit()
        await db.refresh(group1)
        await db.refresh(group2)

        all_groups = await db.execute(select(GroupORM))
        result = all_groups.scalars().all()
        print(result)


        all_students = await db.execute(select(StudentORM))
        result = all_students.scalars().all()
        print(result)

        student1 = StudentORM(
            first_name="Pavel",
            last_name="Dontsov",
            birth_date=datetime.date(year=2005, month=4, day=6),
            enroll_date=datetime.date(year=2005, month=9, day=1),
            group_id=UUID("ea9a7837-5442-411c-8a82-beaf3a43e9dc"),
            group=group1
        )

        db.add(student1)

        await db.commit()
        await db.refresh(student1)

        updated_all_students = await db.execute(select(StudentORM))
        updated_result = updated_all_students.scalars().all()
        print(updated_result)

        break


if __name__ == "__main__":
    asyncio.run(main())
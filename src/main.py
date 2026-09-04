import asyncio
import datetime
from uuid import UUID

from sqlalchemy import select

from src.models.instructor_orm import InstructorORM
from src.models.subject_orm import SubjectORM
from src.models.department_orm import DepartmentORM
from src.models.group_orm import GroupORM
from src.models.student_orm import StudentORM
from src.core.database import init_db, get_db


async def main():
    await init_db()

    async for db in get_db():
        students = await db.execute(select(StudentORM))
        instructors = await db.execute(select(InstructorORM))
        subjects = await db.execute(select(SubjectORM))
        departments = await db.execute(select(DepartmentORM))
        groups = await db.execute(select(GroupORM))

        print(students)

if __name__ == "__main__":
    asyncio.run(main())
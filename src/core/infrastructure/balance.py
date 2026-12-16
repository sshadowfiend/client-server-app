import asyncio
import uuid
from math import ceil

from sqlalchemy import create_engine, delete
from sqlalchemy.orm import selectinload, sessionmaker

from src.core.config import settings
from src.models import DepartmentORM, GroupORM

from .connection_manager import manager

sync_engine = create_engine(
    url=settings.SYNC_DB_URL,
    echo=True,
)

Sync_session = sessionmaker(
    sync_engine,
    expire_on_commit=False,
    autoflush=False
)

def get_sync_db():
    db = Sync_session()
    try:
        yield db
    except Exception:
        db.rollback()
        raise Exception
    finally:
        db.close()


def balance(department_id: uuid.UUID):
    with Sync_session() as db:
        department = db.get(DepartmentORM, department_id,
            options=[
                selectinload(DepartmentORM.students),
                selectinload(DepartmentORM.instructors)
            ]
        )
        department_name = department.name
        students = department.students
        instructors = department.instructors
        count_students = len(students)
        count_instructors = len(instructors)

        # Удаляем старые группы
        db.execute(delete(GroupORM).where(GroupORM.department_id == department_id))
        db.flush()

        a = ceil(count_students / 10)
        b = min(count_students, count_instructors)
        g = max(a, b)
        print(f"a = {a}, b = {b}, g = {g}")

        if g > 0:
            base, extra = divmod(count_students, g)
            sizes = [base + (1 if i < extra else 0) for i in range(g)]
            print(f"sizes = {sizes}")
            print(f"base = {base}, extra = {extra}")

            # Распределяем преподавателей
            per_base, per_extra = divmod(g, count_instructors)
            instructors_for_group = []
            for index, instructor in enumerate(instructors):
                cnt = per_base + (1 if index < per_extra else 0)
                instructors_for_group.extend([instructor] * cnt)

            print(f"instructors_for_group = {instructors_for_group}")

            groups = []
            for i, (size, instructor) in enumerate(zip(sizes, instructors_for_group)):
                g = GroupORM(
                    name=f"{department_name}-{i + 1}",
                    department_id=department_id,
                    instructor_id=instructor.id
                )
                db.add(g)
                groups.append(g)

            db.flush()

            # Распределяем студентов
            cursor = 0
            for g, size in zip(groups, sizes):
                # group = GroupORM, size = 2
                for student in students[cursor : cursor + size]:
                    # students = [StudentORM1, StudentORM2]
                    # 1) students[0: 2] -> students = [StudentORM1, StudentORM2]

                    student.group_id = g.id
                    print(f"student = {student}")
                cursor += size

        db.commit()


async def run_balancing(affected_deps: list[uuid.UUID]):
    try:
        for dep_id in affected_deps:
            await asyncio.to_thread(balance, dep_id)
        await manager.broadcast(
            {
                "event": "balance",
                "status": "completed",
                "affected_departments": list(map(str, affected_deps))
             }
        )
    except Exception as e:
        await manager.broadcast(
            {
                "event": "balance",
                "status": "not_completed",
                "error_message": str(e),
                "affected_departments": list(map(str, affected_deps))
            }
        )



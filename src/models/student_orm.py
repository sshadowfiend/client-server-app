import asyncio
import uuid
from typing import Optional
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Date, LargeBinary, Uuid
from sqlalchemy import select
from src.core.database import Base, init_db, get_db
from datetime import date


class StudentORM(Base):
    __tablename__ = "students"

    student_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    last_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    birth_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    enroll_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    photo: Mapped[Optional[bytes]] = mapped_column(LargeBinary, nullable=True)

    def __repr__(self):
        return (f"<student_id={self.student_id}, first_name={self.first_name}, last_name={self.last_name}, "
                f"birth_date={self.birth_date}, enroll_date={self.enroll_date}>")


'''async def main():
    await init_db()

    async for db in get_db():

        all_students = await db.execute(select(StudentORM))
        result = all_students.scalars().all()
        print(result)

        student1 = StudentORM(
            first_name="Pavel",
            last_name="Dontsov",
            birth_date=date(year=2005, month=4, day=6),
            enroll_date=date(year=2005, month=9, day=1)
        )

        db.add(student1)

        await db.commit()
        await db.refresh(student1)

        updated_all_students = await db.execute(select(StudentORM))
        updated_result = updated_all_students.scalars().all()
        print(updated_result)

        break


if __name__ == "__main__":
    asyncio.run(main())'''

import uuid
from typing import Optional
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Date, LargeBinary, Uuid
from src.core.database import Base
from datetime import date


class InstructorORM(Base):
    __tablename__ = "instructors"

    instructor_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    last_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    birth_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    employ_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    photo: Mapped[Optional[bytes]] = mapped_column(LargeBinary, nullable=True)

    def __repr__(self):
        return (f"<student_id={self.instructor_id}, first_name={self.first_name}, last_name={self.last_name}, "
                f"birth_date={self.birth_date}, enroll_date={self.employ_date}>")

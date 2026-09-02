from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Integer, Date, BLOB
from backend.core.database import Base
from uuid import uuid4
from datetime import date


class StudentORM(Base):
    __tablename__ = "students"

    student_id: Mapped[str] = mapped_column(String, primary_key=True, default_factory=uuid4)
    first_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    last_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    birth_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    enroll_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    #photo:?

    def __repr__(self):
        return f"<>"
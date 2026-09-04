import uuid
from typing import Optional, TYPE_CHECKING, List
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Date, LargeBinary, Uuid, ForeignKey


from src.core.database import Base
from datetime import date
from src.models.annotations import uuid_an, str_an, date_an, employ_date_an, photo_an

if TYPE_CHECKING:
    from src.models.group_orm import GroupORM
    from models.department_orm import DepartmentORM


class InstructorORM(Base):
    __tablename__ = "instructors"

    instructor_id: Mapped[uuid_an]
    first_name: Mapped[str_an]
    last_name: Mapped[str_an]
    birth_date: Mapped[date_an]
    employ_date: Mapped[employ_date_an]
    photo: Mapped[photo_an]

    groups: Mapped[List["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="instructor"
    )

    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.department_id"))
    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="instructors"
    )

    def __repr__(self):
        return (f"<student_id={self.instructor_id}, first_name={self.first_name}, last_name={self.last_name}, "
                f"birth_date={self.birth_date}, enroll_date={self.employ_date}>")

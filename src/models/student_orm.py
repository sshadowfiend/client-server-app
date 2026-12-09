import uuid
from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.infrastructure.database import BaseModel
from src.models.utils.annotations import birth_date, created_at, photo, str_40
from src.models.utils.secodary_tables import subject_student

if TYPE_CHECKING:
    from src.models import DepartmentORM, GroupORM, SubjectORM, GradeORM


class StudentORM(BaseModel):
    __tablename__ = "students"

    first_name: Mapped[str_40]
    last_name: Mapped[str_40]
    birth_date: Mapped[birth_date]
    enroll_date: Mapped[created_at]
    group_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("groups.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )
    department_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("departments.id", ondelete="CASCADE"),
        index=True
    )
    group: Mapped["GroupORM"] = relationship(
        "GroupORM",
        back_populates="students"
    )
    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="students"
    )
    subjects: Mapped[List["SubjectORM"]] = relationship(
        "SubjectORM",
        secondary=subject_student,
        back_populates="students"
    )
    grades: Mapped[List["GradeORM"]] = relationship(
        "GradeORM",
        back_populates="student"
    )

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.core.infrastructure.database import BaseModel

from .utils.annotations import birth_date, created_at, str_60
from .utils.secodary_tables import subject_student

if TYPE_CHECKING:
    from . import DepartmentORM, GradeORM, GroupORM, SubjectORM


class StudentORM(BaseModel):
    __tablename__ = "students"

    first_name: Mapped[str_60]
    last_name: Mapped[str_60]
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

    subjects: Mapped[list["SubjectORM"]] = relationship(
        "SubjectORM",
        secondary=subject_student,
        back_populates="students"
    )

    grades: Mapped[list["GradeORM"]] = relationship(
        "GradeORM",
        back_populates="student",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

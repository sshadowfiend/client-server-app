import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.core.infrastructure.database import BaseModel

from .utils.annotations import str_40
from .utils.secodary_tables import subject_group, subject_student

if TYPE_CHECKING:
    from . import DepartmentORM, GradeORM, GroupORM, StudentORM


class SubjectORM(BaseModel):
    __tablename__ = "subjects"

    name: Mapped[str_40]
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id", ondelete="CASCADE"))

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="subjects"
    )

    students: Mapped[list["StudentORM"]] = relationship(
        "StudentORM",
        secondary=subject_student,
        back_populates="subjects"
    )

    groups: Mapped[list["GroupORM"]] = relationship(
        "GroupORM",
        secondary=subject_group,
        back_populates="subjects"
    )

    grades: Mapped[list["GradeORM"]] = relationship(
        "GradeORM",
        back_populates="subject"
    )

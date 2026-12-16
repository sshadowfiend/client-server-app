import uuid
from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.infrastructure.database import BaseModel
from src.models.utils.annotations import unique_str_40
from src.models.utils.secodary_tables import subject_group

if TYPE_CHECKING:
    from .department_orm import DepartmentORM
    from .instructor_orm import InstructorORM
    from .student_orm import StudentORM
    from .subject_orm import SubjectORM


class GroupORM(BaseModel):
    __tablename__ = "groups"

    name: Mapped[unique_str_40]
    instructor_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("instructors.id", ondelete="SET NULL"),
        nullable=True
    )
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id", ondelete="CASCADE"))

    students: Mapped[List["StudentORM"]] = relationship(
        "StudentORM",
        back_populates="group"
    )

    instructor: Mapped["InstructorORM"] = relationship(
        "InstructorORM",
        back_populates="groups"
    )

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="groups"
    )

    subjects: Mapped[List["SubjectORM"]] = relationship(
        "SubjectORM",
        secondary=subject_group,
        back_populates="groups"
    )

from sqlalchemy.orm import Mapped, relationship
from typing import TYPE_CHECKING, List
from src.core.infrastructure.database import BaseModel
from .utils.annotations import unique_str_40

if TYPE_CHECKING:
    from .subject_orm import SubjectORM
    from .instructor_orm import InstructorORM
    from .group_orm import GroupORM
    from .student_orm import StudentORM


class DepartmentORM(BaseModel):
    __tablename__ = "departments"

    name: Mapped[unique_str_40]

    subjects: Mapped[List["SubjectORM"]] = relationship(
        "SubjectORM",
        back_populates="department"
    )

    instructors: Mapped[List["InstructorORM"]] = relationship(
        "InstructorORM",
        back_populates="department"
    )

    groups: Mapped[List["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="department"
    )

    students: Mapped[List["StudentORM"]] = relationship(
        "StudentORM",
        back_populates="department"
    )

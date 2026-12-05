from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, relationship

from src.core.infrastructure.database import BaseModel

from .utils.annotations import unique_str_40

if TYPE_CHECKING:
    from .group_orm import GroupORM
    from .instructor_orm import InstructorORM
    from .student_orm import StudentORM
    from .subject_orm import SubjectORM


class DepartmentORM(BaseModel):
    __tablename__ = "departments"

    name: Mapped[unique_str_40]

    subjects: Mapped[list["SubjectORM"]] = relationship(
        "SubjectORM",
        back_populates="department"
    )

    instructors: Mapped[list["InstructorORM"]] = relationship(
        "InstructorORM",
        back_populates="department"
    )

    groups: Mapped[list["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="department"
    )

    students: Mapped[list["StudentORM"]] = relationship(
        "StudentORM",
        back_populates="department"
    )

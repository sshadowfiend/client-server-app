import uuid
from sqlalchemy import ForeignKey
from typing import TYPE_CHECKING, List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.infrastructure.database import BaseModel
from src.models.utils.secodary_tables import subject_student, subject_group
from src.models.utils.annotations import str_40

if TYPE_CHECKING:
    from src.models.department_orm import DepartmentORM
    from src.models.student_orm import StudentORM
    from src.models.group_orm import GroupORM


class SubjectORM(BaseModel):
    __tablename__ = "subjects"

    name: Mapped[str_40]
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id"))

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="subjects"
    )

    students: Mapped[List["StudentORM"]] = relationship(
        "StudentORM",
        secondary=subject_student,
        back_populates="subjects"
    )

    groups: Mapped[List["GroupORM"]] = relationship(
        "GroupORM",
        secondary=subject_group,
        back_populates="subjects"
    )

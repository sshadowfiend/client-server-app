from sqlalchemy.orm import Mapped, relationship
from typing import TYPE_CHECKING, List
from src.core.infrastructure.database import BaseModel
from .utils.annotations import str_40

if TYPE_CHECKING:
    from src.models.subject_orm import SubjectORM
    from src.models.instructor_orm import InstructorORM
    from src.models.group_orm import GroupORM


class DepartmentORM(BaseModel):
    __tablename__ = "departments"

    name: Mapped[str_40]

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

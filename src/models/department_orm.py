from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING, List
from src.core.database import Base
from src.models.annotations import uuid_an, str_an

if TYPE_CHECKING:
    from src.models.subject_orm import SubjectORM
    from src.models.instructor_orm import InstructorORM
    from src.models.group_orm import GroupORM


class DepartmentORM(Base):
    __tablename__ = "departments"

    department_id: Mapped[uuid_an]
    name: Mapped[str_an]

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

    def __repr__(self) -> str:
        return f"<department_id={self.department_id}, name={self.name}>"


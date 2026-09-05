import uuid
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING
from src.core.database import Base
from src.models.utils.secodary_tables import subject_group
from src.models.utils.annotations import uuid_an, unique_str_an

if TYPE_CHECKING:
    from src.models.student_orm import StudentORM
    from src.models.instructor_orm import InstructorORM
    from src.models.department_orm import DepartmentORM
    from src.models.subject_orm import SubjectORM


class GroupORM(Base):
    __tablename__ = "groups"

    group_id: Mapped[uuid_an]
    name: Mapped[unique_str_an]

    students: Mapped[List["StudentORM"]] = relationship(
        "StudentORM",
        back_populates="group"
    )

    instructor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("instructors.instructor_id"))
    instructor: Mapped["InstructorORM"] = relationship(
        "InstructorORM",
        back_populates="groups"
    )

    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.department_id"))
    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="groups"
    )

    subjects: Mapped[List["SubjectORM"]] = relationship(
        "SubjectORM",
        secondary=subject_group,
        back_populates="groups"
    )

    def __repr__(self) -> str:
        return f"<group_id={self.group_id}, name={self.name}>"

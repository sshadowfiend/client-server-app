import uuid
from typing import TYPE_CHECKING, List
from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship
from src.core.infrastructure.database import BaseModel
from src.models.utils.secodary_tables import subject_student
from src.models.utils.annotations import (
    str_40, birth_date, created_at, photo
)

if TYPE_CHECKING:
    from src.models import GroupORM, SubjectORM, DepartmentORM


class StudentORM(BaseModel):
    __tablename__ = "students"

    first_name: Mapped[str_40]
    last_name: Mapped[str_40]
    birth_date: Mapped[birth_date]
    enroll_date: Mapped[created_at]
    photo: Mapped[photo]
    group_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("groups.id", ondelete="SET NULL"),
        nullable=True,
    )
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id"), nullable=False)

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

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.infrastructure.database import BaseModel
from src.models.utils.grades_enum import GradeValue

if TYPE_CHECKING:
    from src.models import StudentORM, SubjectORM


class GradeORM(BaseModel):
    __tablename__ = "grades"

    value: Mapped[GradeValue] = mapped_column(Integer)

    subject_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("subjects.id", ondelete="CASCADE")
    )
    student_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("students.id", ondelete="CASCADE")
    )
    student: Mapped["StudentORM"] = relationship(
        "StudentORM",
        back_populates="grades"
    )
    subject: Mapped["SubjectORM"] = relationship(
        "SubjectORM",
        back_populates="grades"
    )

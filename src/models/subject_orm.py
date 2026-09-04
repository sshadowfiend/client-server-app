import uuid
from src.core.database import Base
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Uuid, ForeignKey
from src.models.annotations import uuid_an, str_an

if TYPE_CHECKING:
    from src.models.department_orm import DepartmentORM

class SubjectORM(Base):
    __tablename__ = "subjects"

    subject_id: Mapped[uuid_an]
    name: Mapped[str_an]

    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.department_id"))
    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="subjects"
    )

    #Todo student relationship many to many

    def __repr__(self) -> str:
        return f"<subject_id={self.subject_id}, name={self.name}>"

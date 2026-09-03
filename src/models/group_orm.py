import uuid
from sqlalchemy import Uuid, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, TYPE_CHECKING
from src.core.database import Base

if TYPE_CHECKING:
    from src.models.student_orm import StudentORM


class GroupORM(Base):
    __tablename__ = "groups"

    group_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(40), index=True, unique=True)
    students: Mapped[List["StudentORM"]] = relationship("StudentORM", back_populates="group", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<group_id={self.group_id}, name={self.name}, students={self.students}>"

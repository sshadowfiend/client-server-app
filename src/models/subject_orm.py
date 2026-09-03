import uuid
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Uuid


class SubjectORM(Base):
    __tablename__ = "subjects"

    subject_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(40), nullable=False, index=True, unique=True)

    def __repr__(self) -> str:
        return f"<subject_id={self.subject_id}, name={self.name}>"

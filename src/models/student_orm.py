import uuid
from typing import Optional, List, TYPE_CHECKING
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Date, LargeBinary, Uuid, ForeignKey, ARRAY, select
from src.core.database import Base
from src.models.annotations import str_an, uuid_an, date_an, employ_date_an, photo_an


if TYPE_CHECKING:
    from src.models.group_orm import GroupORM


class StudentORM(Base):
    __tablename__ = "students"

    student_id: Mapped[uuid_an]
    first_name: Mapped[str_an]
    last_name: Mapped[str_an]
    birth_date: Mapped[date_an]
    enroll_date: Mapped[employ_date_an]
    photo: Mapped[photo_an]

    group_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("groups.group_id"))
    group: Mapped["GroupORM"] = relationship(
        "GroupORM",
        back_populates="students"
    )

    # Todo subjects relationship many to many

    def __repr__(self) -> str:
        return (f"<student_id={self.student_id}, first_name={self.first_name}, last_name={self.last_name}, "
                f"birth_date={self.birth_date}, enroll_date={self.enroll_date}>")


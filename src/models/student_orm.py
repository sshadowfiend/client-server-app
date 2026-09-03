import asyncio
import uuid
import datetime
from typing import Optional, List, TYPE_CHECKING
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Date, LargeBinary, Uuid, ForeignKey, ARRAY, select
from src.core.database import Base
from src.models.annotations import ind_str_an, uuid_an, ind_date_an
from src.core.database import init_db, get_db

if TYPE_CHECKING:
    from src.models.group_orm import GroupORM


class StudentORM(Base):
    __tablename__ = "students"
    __table_args__ = {'extend_existing': True}

    student_id: Mapped[uuid_an]
    first_name: Mapped[ind_str_an]
    last_name: Mapped[ind_str_an]
    birth_date: Mapped[ind_date_an]
    enroll_date: Mapped[datetime.date] = mapped_column(Date, default=datetime.datetime.today)
    photo: Mapped[Optional[bytes]] = mapped_column(LargeBinary, nullable=True)

    # Todo связь многие ко многим
    #subjects: Mapped[List[str]] = mapped_column(ARRAY(String), ForeignKey("subjects.name"))

    group_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("groups.group_id"))

    group: Mapped["GroupORM"] = relationship("GroupORM", back_populates="students")


    def __repr__(self) -> str:
        return (f"<student_id={self.student_id}, first_name={self.first_name}, last_name={self.last_name}, "
                f"birth_date={self.birth_date}, enroll_date={self.enroll_date}>"
                f"group_id={self.group_id}, group={self.group}")

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.core.infrastructure.database import BaseModel

from .utils.annotations import birth_date, created_at, str_40

if TYPE_CHECKING:
    from . import DepartmentORM, GroupORM


class InstructorORM(BaseModel):
    __tablename__ = "instructors"

    first_name: Mapped[str_40]
    last_name: Mapped[str_40]
    birth_date: Mapped[birth_date]
    employ_date: Mapped[created_at]
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id", ondelete="CASCADE"))

    groups: Mapped[list["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="instructor"
    )

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="instructors"
    )

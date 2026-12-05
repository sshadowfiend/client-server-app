import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.infrastructure.database import BaseModel
from src.models.utils.annotations import birth_date, created_at, photo, str_40

if TYPE_CHECKING:
    from .department_orm import DepartmentORM
    from .group_orm import GroupORM


class InstructorORM(BaseModel):
    __tablename__ = "instructors"

    first_name: Mapped[str_40]
    last_name: Mapped[str_40]
    birth_date: Mapped[birth_date]
    employ_date: Mapped[created_at]
    photo: Mapped[photo]
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id", ondelete="CASCADE"))

    groups: Mapped[list["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="instructor"
    )

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="instructors"
    )

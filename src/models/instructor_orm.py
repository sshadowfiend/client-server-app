import uuid
from typing import TYPE_CHECKING, List
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey
from src.core.infrastructure.database import BaseModel
from src.models.utils.annotations import (
    str_40, birth_date, created_at, photo
)

if TYPE_CHECKING:
    from src.models.group_orm import GroupORM
    from src.models.department_orm import DepartmentORM


class InstructorORM(BaseModel):
    __tablename__ = "instructors"

    first_name: Mapped[str_40]
    last_name: Mapped[str_40]
    birth_date: Mapped[birth_date]
    employ_date: Mapped[created_at]
    photo: Mapped[photo]
    department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id"))

    groups: Mapped[List["GroupORM"]] = relationship(
        "GroupORM",
        back_populates="instructor"
    )

    department: Mapped["DepartmentORM"] = relationship(
        "DepartmentORM",
        back_populates="instructors"
    )

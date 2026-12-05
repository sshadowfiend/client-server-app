import uuid
from typing import TYPE_CHECKING, Optional

from .human_schemas import HumanBase, HumanResponse, HumanUpdate

if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .group_schemas import GroupResponse


class InstructorBase(HumanBase):
    department_id: uuid.UUID | None = None


class InstructorCreate(InstructorBase):
    ...


class InstructorUpdate(HumanUpdate):
    department_id: uuid.UUID | None = None


class InstructorResponse(HumanResponse, InstructorBase):
    ...


class InstructorFullResponse(InstructorResponse):
    groups: list["GroupResponse"] | None = None
    department: Optional["DepartmentResponse"] = None

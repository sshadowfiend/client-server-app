import uuid
from pydantic import Field
from typing import Annotated, Optional, List, TYPE_CHECKING
from .human_schemas import HumanBase, HumanUpdate, HumanResponse


if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .group_schemas import GroupResponse


class InstructorBase(HumanBase):
    department_id: Annotated[Optional[uuid.UUID], Field(default=None)]


class InstructorCreate(InstructorBase):
    ...


class InstructorUpdate(HumanUpdate, InstructorBase):
    ...


class InstructorResponse(HumanResponse, InstructorBase):
    ...


class InstructorFullResponse(InstructorResponse):
    groups: Annotated[Optional[List["GroupResponse"]], Field(default=None)]
    department: Annotated[Optional["DepartmentResponse"], Field(default=None)]

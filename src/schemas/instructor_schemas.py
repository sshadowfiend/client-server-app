import uuid
from pydantic import Field
from typing import Annotated, Optional, List, TYPE_CHECKING
from .human_schemas import HumanBase, HumanUpdate, HumanResponse


if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .group_schemas import GroupResponse


class InstructorBase(HumanBase):
    department_id: Optional[uuid.UUID] = None


class InstructorCreate(InstructorBase):
    ...


class InstructorUpdate(HumanUpdate):
    department_id: Optional[uuid.UUID] = None


class InstructorResponse(HumanResponse, InstructorBase):
    ...


class InstructorFullResponse(InstructorResponse):
    groups: Optional[List["GroupResponse"]] = None
    department: Optional["DepartmentResponse"] = None

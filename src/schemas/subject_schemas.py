import uuid
from typing import List, Optional, TYPE_CHECKING
from pydantic import BaseModel, ConfigDict


if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .student_schemas import StudentResponse
    from .group_schemas import GroupResponse


class SubjectResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    department_id: uuid.UUID


class SubjectFullResponse(SubjectResponse):
    department: "DepartmentResponse"
    students: Optional[List["StudentResponse"]] = None
    groups: Optional[List["GroupResponse"]] = None

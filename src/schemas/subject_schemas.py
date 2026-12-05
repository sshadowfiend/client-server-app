import uuid
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict

if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .group_schemas import GroupResponse
    from .student_schemas import StudentResponse


class SubjectResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    department_id: uuid.UUID


class SubjectFullResponse(SubjectResponse):
    department: "DepartmentResponse"
    students: list["StudentResponse"] | None = None
    groups: list["GroupResponse"] | None = None

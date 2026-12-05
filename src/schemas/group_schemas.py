import uuid
from typing import TYPE_CHECKING, Annotated, Optional

from pydantic import BaseModel, ConfigDict, Field

if TYPE_CHECKING:
    from .department_schemas import DepartmentResponse
    from .instructor_schemas import InstructorResponse
    from .student_schemas import StudentResponse
    from .subject_schemas import SubjectResponse


#class GroupSchema(BaseModel):


class GroupBase(BaseModel):
    name: Annotated[str, Field(min_length=2, max_length=30)]
    department_id: uuid.UUID
    instructor_id: uuid.UUID | None = None


class GroupCreate(GroupBase):
    ...


class GroupUpdate(GroupBase):
    name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]


class GroupResponse(GroupBase):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID


class GroupFullResponse(GroupResponse):
    students: list["StudentResponse"] | None = None
    subjects: list["SubjectResponse"] | None = None
    instructor: Optional["InstructorResponse"] = None
    department: Optional["DepartmentResponse"] = None

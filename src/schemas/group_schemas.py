import uuid
from typing import Annotated, List, Optional, TYPE_CHECKING
from pydantic import BaseModel, ConfigDict, Field


if TYPE_CHECKING:
    from .student_schemas import StudentResponse
    from .department_schemas import DepartmentResponse
    from .subject_schemas import SubjectResponse
    from .instructor_schemas import InstructorResponse


#class GroupSchema(BaseModel):


class GroupBase(BaseModel):
    name: Annotated[str, Field(min_length=2, max_length=30)]
    department_id: uuid.UUID
    instructor_id: Optional[uuid.UUID] = None


class GroupCreate(GroupBase):
    ...


class GroupUpdate(GroupBase):
    name: Annotated[Optional[str], Field(min_length=2, max_length=30, default=None)]


class GroupResponse(GroupBase):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID


class GroupFullResponse(GroupResponse):
    students: Optional[List["StudentResponse"]] = None
    subjects: Optional[List["SubjectResponse"]] = None
    instructor: Optional["InstructorResponse"] = None
    department: Optional["DepartmentResponse"] = None

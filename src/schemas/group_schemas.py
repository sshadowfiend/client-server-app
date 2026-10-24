import uuid
from typing import Annotated, List, Optional, TYPE_CHECKING
from pydantic import BaseModel, ConfigDict, Field


if TYPE_CHECKING:
    from .student_schemas import StudentResponse
    from .department_schemas import DepartmentResponse
    from .subject_schemas import SubjectResponse


class GroupBase(BaseModel):
    name: Annotated[str, Field(min_length=2, max_length=30)]
    instructor_id: Annotated[Optional[uuid.UUID], Field(default=None)]
    department_id: Annotated[Optional[uuid.UUID], Field(default=None)]


class GroupCreate(GroupBase):
    ...


class GroupUpdate(BaseModel):
    name: Annotated[Optional[str], Field(min_length=2, max_length=30, default=None)]
    instructor_id: Annotated[Optional[uuid.UUID], Field(default=None)]
    department_id: Annotated[Optional[uuid.UUID], Field(default=None)]


class GroupResponse(GroupBase):

    model_config = ConfigDict(from_attributes=True)

    id: Annotated[uuid.UUID, Field()]
    instructor_id: Annotated[uuid.UUID, Field()]
    department_id: Annotated[uuid.UUID, Field()]


class GroupFullResponse(GroupResponse):
    students: Annotated[Optional[List["StudentResponse"]], Field(default=None)]
    subjects: Annotated[Optional[List["SubjectResponse"]], Field(default=None)]
    instructor: Annotated[None, Field(default=None)]
    department: Annotated[Optional["DepartmentResponse"], Field(default=None)]

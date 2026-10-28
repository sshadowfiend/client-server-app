import uuid
from pydantic import BaseModel, ConfigDict
from typing import Optional, List, TYPE_CHECKING


if TYPE_CHECKING:
    from .subject_schemas import SubjectResponse
    from .group_schemas import GroupResponse
    from .instructor_schemas import InstructorResponse
    from .student_schemas import StudentResponse



class DepartmentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str


class DepartmentFullResponse(DepartmentResponse):
    subjects: List["SubjectResponse"]
    instructors: Optional[List["InstructorResponse"]] = None
    groups: Optional[List["GroupResponse"]] = None
    students: Optional[List["StudentResponse"]] = None

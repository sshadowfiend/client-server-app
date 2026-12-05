import uuid
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict

if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .instructor_schemas import InstructorResponse
    from .student_schemas import StudentResponse
    from .subject_schemas import SubjectResponse



class DepartmentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str


class DepartmentFullResponse(DepartmentResponse):
    subjects: list["SubjectResponse"]
    instructors: list["InstructorResponse"] | None = None
    groups: list["GroupResponse"] | None = None
    students: list["StudentResponse"] | None = None

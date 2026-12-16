from .department_schemas import DepartmentFullResponse, DepartmentResponse
from .group_schemas import GroupCreate, GroupFullResponse, GroupResponse, GroupUpdate
from .instructor_schemas import (
    InstructorCreate,
    InstructorEdit,
    InstructorEmploy,
    InstructorResponse,
    InstructorUpdate,
)
from .student_schemas import (
    StudentCreate,
    StudentEdit,
    StudentEnroll,
    StudentResponse,
    StudentUpdate,
)
from .subject_schemas import SubjectFullResponse, SubjectResponse

__all__ = [
    "DepartmentFullResponse",
    "DepartmentResponse",
    "GroupCreate",
    "GroupFullResponse",
    "GroupResponse",
    "GroupUpdate",
    "InstructorCreate",
    "InstructorEdit",
    "InstructorEmploy",
    "InstructorResponse",
    "InstructorUpdate",
    "StudentCreate",
    "StudentEdit",
    "StudentEnroll",
    "StudentResponse",
    "StudentUpdate",
    "SubjectFullResponse",
    "SubjectResponse"
]
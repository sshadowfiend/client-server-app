from .department import DepartmentResponse
from .grades import GradeAssign, GradeCreate, GradeEdit, GradeResponse, GradeUpdate
from .group import GroupResponse
from .instructor import (
    InstructorCreate,
    InstructorEdit,
    InstructorEmploy,
    InstructorResponse,
    InstructorUpdate,
)
from .student import (
    StudentCreate,
    StudentEdit,
    StudentEnroll,
    StudentResponse,
    StudentUpdate,
    StudentWithGrades,
)
from .subject import SubjectResponse

__all__ = [
    "DepartmentResponse",
    "GradeAssign",
    "GradeCreate",
    "GradeEdit",
    "GradeResponse",
    "GradeUpdate",
    "GroupResponse",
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
    "StudentWithGrades",
    "SubjectResponse"
]
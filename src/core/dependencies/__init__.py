from .instructor_service import InstructorServiceDep
from .session import SessionDep
from .student_service import StudentServiceDep
from .department_service import DepartmentServiceDep
from .group_service import GroupServiceDep
from .subject_service import SubjectServiceDep
from .grade_service import GradeServiceDep

__all__ = [
    "InstructorServiceDep",
    "SessionDep",
    "StudentServiceDep",
    "DepartmentServiceDep",
    "GroupServiceDep",
    "SubjectServiceDep",
    "GradeServiceDep"
]

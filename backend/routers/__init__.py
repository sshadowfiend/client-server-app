from .department import router as department_router
from .grade import router as grade_router
from .group import router as group_router
from .instructor import router as instructor_router
from .student import router as student_router
from .subject import router as subject_router

__all__ = [
    "department_router",
    "grade_router",
    "group_router",
    "instructor_router",
    "student_router",
    "subject_router"
]
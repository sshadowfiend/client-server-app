class DomainError(Exception):
    status_code: int
    detail: str

    def __init__(self, message: str | None = None) -> None:
        self.message = message


class StudentNotFound(DomainError):
    status_code = 404
    detail = "Student not found"


class SameDepartmentTransfer(DomainError):
    status_code = 409
    detail = "Can't transfer to the same department"


class InstructorsAbsent(DomainError):
    status_code = 409
    detail = "No instructors on department"


class InstructorNotFound(DomainError):
    status_code = 404
    detail = "Instructor not found"


class LastInstructor(DomainError):
    status_code = 409
    detail = "Can't transfer or delete last instructor"


class DepartmentNotFound(DomainError):
    status_code = 404
    detail = "Department not found"


class GroupNotFound(DomainError):
    status_code = 404
    detail = "Group not found"


class SubjectNotFound(DomainError):
    status_code = 404
    detail = "Subject not found"


class GradeNotFound(DomainError):
    status_code = 404
    detail = "Grade not found"

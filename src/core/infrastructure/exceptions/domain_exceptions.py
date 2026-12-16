class DomainError(Exception):
    status_code: int = 400
    detail: str
    def __init__(self, message: str):
            self.detail = message


class StudentNotFound(DomainError):
    status_code = 404




class ValidationException(Exception):
    status_code: int = 422
    detail: str


class IncorrectDate(ValidationException):
    detail = 'Incorrect date'

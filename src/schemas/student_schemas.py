import uuid
import datetime
from typing import TYPE_CHECKING, Annotated, Optional

from pydantic import BaseModel, Field, ConfigDict, field_validator


if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .subject_schemas import SubjectResponse


class StudentBase(BaseModel):
    first_name: Annotated[str, Field(min_length=2, max_length=30)]
    last_name: Annotated[str, Field(min_length=2, max_length=30)]
    birth_date: datetime.date

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value: datetime.date) -> datetime.date:
        current_date = datetime.date.today()
        if value.year < 1900 or value > current_date:
            raise ValueError("Incorrect date")
        return value


class StudentCreate(StudentBase):
    department_id: uuid.UUID


class StudentUpdate(BaseModel):
    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None
    enroll_date: datetime.date | None = None
    department_id: uuid.UUID | None = None
    group_id: uuid.UUID | None = None


class StudentFilters(BaseModel):
    department_name: str | None = None
    group_name: str | None = None

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "department_name": "ikss",
                    "group_name": "ikss-1"
                }
            ]
        }
    )


class StudentEnroll(StudentBase):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "first_name": "FirstName",
                    "last_name": "LastName",
                    "birth_date": "2005-04-06",
                    "department_name": "ikss",
                }
            ]
        }
    )


class StudentEdit(BaseModel):
    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value: datetime.date | None) -> datetime.date | None:
        if value is None:
            return None
        current_date = datetime.date.today()
        if value.year < 1900 or value > current_date:
            raise ValueError("Incorrect date")
        return value

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "first_name": "NewFirstName",
                    "last_name": "NewLastName",
                    "birth_date": "2006-04-06"
                }
            ]
        }
    )


class StudentTransfer(BaseModel):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "department_name": "ikss"
                }
            ]
        }
    )


class StudentResponse(StudentBase):
    id: uuid.UUID
    department_id: uuid.UUID
    group_id: uuid.UUID | None = None
    enroll_date: datetime.date

    model_config = ConfigDict(from_attributes=True)



'''class StudentFullResponse(StudentResponse):
    group: Optional["GroupResponse"] = None
    subjects: list["SubjectResponse"] | None = None'''


import datetime
import uuid
from typing import TYPE_CHECKING, Optional, Annotated

from pydantic import BaseModel, field_validator, Field, ConfigDict


class InstructorBase(BaseModel):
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


class InstructorCreate(InstructorBase):
    department_id: uuid.UUID


class InstructorUpdate(BaseModel):
    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None
    employ_date: datetime.date | None = None
    department_id: uuid.UUID | None = None


class InstructorEmploy(InstructorCreate):

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "first_name": "Instructor_first_name",
                    "last_name": "Instructor_last_name",
                    "birth_date": "1990-04-06",
                    "department_id": "18249ab3-30a9-4852-b533-2e89f080ff88",
                }
            ]
        }
    )


class InstructorResponse(InstructorBase):
    id: uuid.UUID
    employ_date: datetime.date
    department_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


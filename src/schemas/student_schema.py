import datetime
import uuid
from typing import Annotated, Optional, List
from pydantic import BaseModel, Field, field_validator, ValidationError, ConfigDict


class StudentBase(BaseModel):

    first_name: Annotated[str, Field(min_length=2, max_length=30)]
    last_name: Annotated[str, Field(min_length=2, max_length=30)]
    birth_date: Annotated[datetime.date, Field()]
    enroll_date: Annotated[datetime.date, Field()]
    photo: Annotated[Optional[bytes], Field(default=None)]

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value: datetime.date) -> datetime.date:
        current_date = datetime.date.today()
        if value.year < 1900 or value > current_date:
            raise ValidationError("Некорректная дата рождения")
        return value


class StudentCreate(StudentBase):
    ...


class StudentResponse(StudentBase):

    model_config = ConfigDict(from_attributes=True)

    #subjects: Annotated[List[str], Field(default=None)]
    #group: Annotated[str, Field(default=None)]
    group_id: Annotated[uuid.UUID | None, Field(default=None)]
    student_id: Annotated[uuid.UUID, Field()]


class StudentUpdate(BaseModel):

    first_name: Annotated[str, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str, Field(min_length=2, max_length=30, default=None)]
    birth_date: Annotated[datetime.date, Field(default=None)]
    enroll_date: Annotated[datetime.date, Field(default=None)]
    photo: Annotated[Optional[bytes], Field(default=None)]
    group_id: Annotated[uuid.UUID, Field(default=None)]

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value: datetime.date) -> datetime.date:
        current_date = datetime.date.today()
        if value.year < 1900 or value > current_date:
            raise ValidationError("Некорректная дата рождения")
        return value


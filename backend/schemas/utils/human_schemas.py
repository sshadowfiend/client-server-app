import datetime
import uuid
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, field_validator


class HumanBase(BaseModel):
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


class HumanCreate(HumanBase):
    department_id: uuid.UUID


class HumanEdit(BaseModel):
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
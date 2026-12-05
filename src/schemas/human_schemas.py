import datetime
import uuid
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, field_validator


class HumanBase(BaseModel):

    first_name: Annotated[str, Field(min_length=2, max_length=30)]
    last_name: Annotated[str, Field(min_length=2, max_length=30)]
    birth_date: datetime.date
    photo: bytes | None = None

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value: datetime.date) -> datetime.date:
        current_date = datetime.date.today()
        if value.year < 1900 or value > current_date:
            raise ValueError("Incorrect date")
        return value


class HumanUpdate(HumanBase):

    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None
    enroll_date: datetime.date | None = None


class HumanResponse(HumanBase):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    enroll_date: datetime.date

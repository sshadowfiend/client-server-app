import datetime
import uuid
from typing import Annotated, Optional
from pydantic import BaseModel, Field, field_validator, ValidationError, ConfigDict


class HumanBase(BaseModel):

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
            raise ValidationError("Incorrect date")
        return value


class HumanUpdate(HumanBase):

    first_name: Annotated[str, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str, Field(min_length=2, max_length=30, default=None)]
    birth_date: Annotated[datetime.date, Field(default=None)]
    enroll_date: Annotated[datetime.date, Field(default=None)]


class HumanResponse(HumanBase):

    model_config = ConfigDict(from_attributes=True)

    id: Annotated[uuid.UUID, Field()]

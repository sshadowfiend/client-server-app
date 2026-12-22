import datetime
import uuid
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from .utils.human_schemas import HumanBase, HumanCreate, HumanEdit


class InstructorBase(HumanBase):
    ...


class InstructorCreate(HumanCreate):
    ...


class InstructorEdit(HumanEdit):
    ...


class InstructorUpdate(BaseModel):
    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None
    employ_date: datetime.date | None = None
    department_id: uuid.UUID | None = None


class InstructorResponse(InstructorBase):
    id: uuid.UUID
    employ_date: datetime.date
    department_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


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

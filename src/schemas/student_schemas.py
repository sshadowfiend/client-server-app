import datetime
import uuid
from typing import Annotated, List

from pydantic import BaseModel, ConfigDict, Field

from .utils.human_schemas import HumanBase, HumanCreate, HumanEdit

from .grades_schemas import GradeResponse


class StudentBase(HumanBase):
    ...


class StudentCreate(HumanCreate):
    ...


class StudentEdit(HumanEdit):
    ...


class StudentUpdate(BaseModel):
    first_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    last_name: Annotated[str | None, Field(min_length=2, max_length=30, default=None)]
    birth_date: datetime.date | None = None
    enroll_date: datetime.date | None = None
    department_id: uuid.UUID | None = None
    group_id: uuid.UUID | None = None


class StudentResponse(StudentBase):
    id: uuid.UUID
    department_id: uuid.UUID
    group_id: uuid.UUID | None = None
    enroll_date: datetime.date

    model_config = ConfigDict(from_attributes=True)


class StudentWithGrades(StudentResponse):
    grades: List["GradeResponse"]


class StudentEnroll(StudentCreate):

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "first_name": "Student_first_name",
                    "last_name": "Student_last_name",
                    "birth_date": "2005-04-06",
                    "department_id": "18249ab3-30a9-4852-b533-2e89f080ff88",
                }
            ]
        }
    )

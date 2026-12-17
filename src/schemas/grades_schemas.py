import uuid

from pydantic import BaseModel, ConfigDict
from src.models.utils.grades_enum import GradeValue


class GradeBase(BaseModel):
    value: GradeValue
    student_id: uuid.UUID
    subject_id: uuid.UUID


class GradeCreate(GradeBase):
    id: uuid.UUID


class GradeUpdate(BaseModel):
    value: GradeValue | None = None


class GradeAssign(GradeCreate):
    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "value": "5",
                    "student_id": "18249ab3-30a9-4852-b533-2e89f080ff88",
                    "subject_id": "18249ab3-30a9-4852-b533-2e89f080ff88"
                }
            ]
        }
    )


class GradeEdit(GradeUpdate):
    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "value": "4"
                }
            ]
        }
    )


class GradeResponse(GradeBase):
    id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


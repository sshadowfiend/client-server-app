import uuid
from typing import TYPE_CHECKING, Annotated, Optional

from pydantic import BaseModel, Field

from .human_schemas import HumanBase, HumanResponse, HumanUpdate

if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .subject_schemas import SubjectResponse


class StudentBase(HumanBase):
    group_id: uuid.UUID | None = None


class StudentCreate(StudentBase):
    department_id: uuid.UUID


class StudentEnroll(StudentBase):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]


class StudentTransfer(BaseModel):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]


class StudentUpdate(HumanUpdate):
    group_id: uuid.UUID | None = None
    department_id: uuid.UUID | None = None


class StudentResponse(HumanResponse, StudentBase):
    department_id: uuid.UUID


class StudentFullResponse(StudentResponse):
    group: Optional["GroupResponse"] = None
    subjects: list["SubjectResponse"] | None = None


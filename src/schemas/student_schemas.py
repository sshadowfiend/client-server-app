import uuid
from typing import Annotated, List, Optional, TYPE_CHECKING
from pydantic import Field
from .human_schemas import HumanBase, HumanUpdate, HumanResponse


if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .subject_schemas import SubjectResponse


class StudentBase(HumanBase):
    group_id: Annotated[Optional[uuid.UUID], Field(default=None)]


class StudentCreate(StudentBase):
    ...


class StudentUpdate(HumanUpdate, StudentBase):
    ...


class StudentResponse(HumanResponse, StudentBase):
    ...


class StudentFullResponse(StudentResponse):
    group: Annotated[Optional["GroupResponse"], Field(default=None)]
    subjects: Annotated[Optional[List["SubjectResponse"]], Field(default=None)]

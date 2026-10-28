import uuid
from typing import List, Optional, TYPE_CHECKING
from .human_schemas import HumanBase, HumanUpdate, HumanResponse


if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .subject_schemas import SubjectResponse


class StudentBase(HumanBase):
    group_id: Optional[uuid.UUID] = None
    department_id: uuid.UUID


class StudentCreate(StudentBase):
    ...


class StudentUpdate(HumanUpdate):
    group_id: Optional[uuid.UUID] = None
    department_id: Optional[uuid.UUID] = None


class StudentResponse(HumanResponse, StudentBase):
    ...


class StudentFullResponse(StudentResponse):
    group: Optional["GroupResponse"] = None
    subjects: Optional[List["SubjectResponse"]] = None

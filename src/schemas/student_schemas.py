import uuid
import datetime
from pydantic import Field, BaseModel
from typing import List, Optional, TYPE_CHECKING, Annotated
from .human_schemas import HumanBase, HumanUpdate, HumanResponse


if TYPE_CHECKING:
    from .group_schemas import GroupResponse
    from .subject_schemas import SubjectResponse


class StudentBase(HumanBase):
    group_id: Optional[uuid.UUID] = None


class StudentCreate(StudentBase):
    department_id: uuid.UUID


class StudentEnroll(StudentBase):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]


class StudentTransfer(BaseModel):
    department_name: Annotated[str, Field(min_length=2, max_length=30)]


class StudentUpdate(HumanUpdate):
    group_id: Optional[uuid.UUID] = None
    department_id: Optional[uuid.UUID] = None



class StudentResponse(HumanResponse, StudentBase):
    department_id: uuid.UUID


class StudentFullResponse(StudentResponse):
    group: Optional["GroupResponse"] = None
    subjects: Optional[List["SubjectResponse"]] = None


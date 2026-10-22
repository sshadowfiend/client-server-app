import uuid
from typing import Annotated, List, Optional
from pydantic import BaseModel, ConfigDict, Field
from src.schemas.student_schema import StudentResponse


class GroupBase(BaseModel):
    name: Annotated[str, Field(min_length=2, max_length=30)]


class GroupCreate(GroupBase):
    ...


class GroupResponse(GroupBase):

    model_config = ConfigDict(from_attributes=True)

    group_id: Annotated[uuid.UUID, Field()]
    students: Annotated[List["StudentResponse"], Field()]
    instructor_id: Annotated[uuid.UUID, Field()]
    department_id: Annotated[uuid.UUID, Field()]

    # Todo изменить аннотации на соответствующие схемы
    instructor: Annotated[str, Field()]
    department: Annotated[str, Field()]
    subjects: Annotated[str, Field()]


class GroupUpdate(BaseModel):
    name: Annotated[Optional[str], Field(min_length=2, max_length=30)]

    # Todo добавить остальные поля
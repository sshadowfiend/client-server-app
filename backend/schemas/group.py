import uuid
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class GroupResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: Annotated[str, Field(min_length=2, max_length=30)]
    department_id: uuid.UUID
    instructor_id: uuid.UUID | None = None

import uuid

from pydantic import BaseModel, ConfigDict


class SubjectResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    department_id: uuid.UUID

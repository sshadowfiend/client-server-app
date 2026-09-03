import uuid
import datetime
from typing import Annotated
from sqlalchemy import String, Uuid, Date
from sqlalchemy.orm import mapped_column


ind_str_an = Annotated[str, mapped_column(String(40), nullable=False)]
uuid_an = Annotated[uuid.UUID, mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)]
ind_date_an = Annotated[datetime.date, mapped_column(Date, nullable=False)]



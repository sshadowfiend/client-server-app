import uuid
import datetime
from typing import Annotated, Optional
from sqlalchemy import String, Uuid, Date, LargeBinary
from sqlalchemy.orm import mapped_column


str_an = Annotated[str, mapped_column(String(40), nullable=False)]
date_an = Annotated[datetime.date, mapped_column(Date, nullable=False)]
unique_str_an = Annotated[str, mapped_column(String(40), nullable=False, unique=True)]
photo_an = Annotated[Optional[bytes], mapped_column(LargeBinary, nullable=True, default=None)]
employ_date_an = Annotated[datetime.date, mapped_column(Date, default=datetime.datetime.today)]
uuid_an = Annotated[uuid.UUID, mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)]

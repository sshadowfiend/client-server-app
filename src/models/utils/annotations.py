import datetime
from typing import Annotated

from sqlalchemy import Date, LargeBinary, String, func
from sqlalchemy.orm import mapped_column

str_40 = Annotated[str, mapped_column(String(40), nullable=False)]

birth_date = Annotated[datetime.date, mapped_column(Date, nullable=False)]

unique_str_40 = Annotated[str, mapped_column(String(40), nullable=False, unique=True)]

photo = Annotated[bytes | None, mapped_column(LargeBinary, nullable=True, default=None)]

created_at = Annotated[datetime.date, mapped_column(Date, server_default=func.current_date())]

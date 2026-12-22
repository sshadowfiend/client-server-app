import datetime
from typing import Annotated

from sqlalchemy import Date, String, func
from sqlalchemy.orm import mapped_column

str_60 = Annotated[str, mapped_column(String(60), nullable=False)]

birth_date = Annotated[datetime.date, mapped_column(Date, nullable=False)]

unique_str_60 = Annotated[str, mapped_column(String(60), nullable=False, unique=True)]

created_at = Annotated[datetime.date, mapped_column(Date, server_default=func.current_date())]

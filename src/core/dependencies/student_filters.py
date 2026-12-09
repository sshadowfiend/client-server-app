from typing import Annotated
from fastapi import Depends

from src.schemas import StudentFilters


StudentFiltersDep = Annotated[StudentFilters, Depends()]

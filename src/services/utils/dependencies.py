from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.student_service import StudentService
from src.core.database import get_db


async def get_student_service(db: AsyncSession = Depends(get_db)) -> StudentService:
    return StudentService(db=db)

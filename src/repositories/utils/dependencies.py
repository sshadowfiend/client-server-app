from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.repositories.student_repo import StudentRepo
from src.core.database import get_db


async def get_student_repo(db: AsyncSession = Depends(get_db)):
    return StudentRepo(db=db)
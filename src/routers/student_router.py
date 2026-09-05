import uuid
from typing import List
from fastapi import APIRouter, Depends, status
from src.schemas.student_schema import StudentResponse, StudentCreate
from src.services.student_service import StudentService
from src.services.utils.dependencies import get_student_service


router = APIRouter(
    prefix="/students",
    tags=["students"]
)


@router.get("", response_model=List[StudentResponse], status_code=status.HTTP_200_OK)
async def get_all(service: StudentService = Depends(get_student_service)):
    return await service.get_all()


@router.get("/{student_id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(student_id: uuid.UUID, service: StudentService = Depends(get_student_service)):
    return await service.get_by_id(student_id=student_id)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create(payload: StudentCreate, service: StudentService = Depends(get_student_service)):
    return await service.create(payload=payload)

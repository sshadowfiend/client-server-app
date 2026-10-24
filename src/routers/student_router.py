import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from src.schemas.student_schemas import StudentResponse, StudentCreate, StudentUpdate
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


@router.patch("/{student_id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def update(payload: StudentUpdate, student_id: uuid.UUID, service: StudentService = Depends(get_student_service)):
    return await service.update(payload=payload, student_id=student_id)


@router.delete("/{student_id}", status_code=status.HTTP_200_OK)
async def delete(student_id: uuid.UUID, service: StudentService = Depends(get_student_service)):
    result = await service.delete(student_id=student_id)
    if result:
        return JSONResponse(result)
    return None
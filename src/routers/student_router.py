import uuid
from typing import List
from fastapi import APIRouter, Depends, status
from src.schemas.student_schemas import StudentResponse, StudentCreate, StudentUpdate
from src.services.student_service import StudentService
from src.services.utils.dependencies import StudentServiceDep


router = APIRouter(
    prefix="/students",
    tags=["students"]
)


@router.get("", response_model=List[StudentResponse], status_code=status.HTTP_200_OK)
async def get_all(service: StudentServiceDep):
    return await service.list()


@router.get("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: StudentServiceDep):
    return await service.get_by_id(id=id)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create(payload: StudentCreate, service: StudentServiceDep):
    return await service.create(payload=payload)


@router.patch("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def update(payload: StudentUpdate, id: uuid.UUID, service: StudentServiceDep):
    return await service.update(payload=payload, id=id)


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def delete(id: uuid.UUID, service: StudentServiceDep):
    return await service.delete(id=id)

import uuid
from typing import List
from wsgiref.simple_server import server_version

from fastapi import APIRouter, Depends, status
from src.schemas.student_schemas import StudentResponse, StudentEnroll, StudentUpdate, StudentTransfer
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
async def enroll(payload: StudentEnroll, service: StudentServiceDep):
    return await service.enroll(payload=payload)


@router.post("/{id}/transfer", response_model=StudentResponse, status_code=status.HTTP_202_ACCEPTED)
async def transfer(payload: StudentTransfer, id: uuid.UUID, service: StudentServiceDep):
    return await service.transfer(payload=payload, student_id=id)


@router.patch("/{id}", response_model=StudentResponse, status_code=status.HTTP_202_ACCEPTED)
async def update(payload: StudentUpdate, id: uuid.UUID, service: StudentServiceDep):
    return await service.update(payload=payload, id=id)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(id: uuid.UUID, service: StudentServiceDep):
    return await service.delete(id=id)

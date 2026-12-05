import uuid
from typing import List
from fastapi import APIRouter, status, BackgroundTasks
from src.schemas.student_schemas import StudentResponse, StudentEnroll, StudentUpdate, StudentTransfer
from src.services.utils.dependencies import StudentServiceDep
from src.core.infrastructure.balance import run_balancing


router = APIRouter(
    prefix="/students",
    tags=["students"]
)


@router.get("", response_model=List[StudentResponse], status_code=status.HTTP_200_OK)
async def get_all(service: StudentServiceDep):
    return await service.list()


@router.get("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: StudentServiceDep):
    return await service.get_orm_by_id(id=id)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def enroll(payload: StudentEnroll, service: StudentServiceDep, bg: BackgroundTasks):
    result = await service.enroll(payload=payload)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.post("/{id}/transfer", response_model=StudentResponse, status_code=status.HTTP_202_ACCEPTED)
async def transfer(payload: StudentTransfer, id: uuid.UUID, service: StudentServiceDep, bg: BackgroundTasks):
    result= await service.transfer(payload=payload, id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(id: uuid.UUID, service: StudentServiceDep, bg: BackgroundTasks):
    result = await service.expel(id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.patch("/{id}", response_model=StudentResponse, status_code=status.HTTP_202_ACCEPTED)
async def update(payload: StudentUpdate, id: uuid.UUID, service: StudentServiceDep):
    return await service.update(payload=payload, id=id)

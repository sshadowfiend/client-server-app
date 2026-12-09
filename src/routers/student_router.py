import uuid

from fastapi import APIRouter, BackgroundTasks, status

from src.core.infrastructure.balance import run_balancing
from src.schemas import (
    StudentEnroll,
    StudentResponse,
    StudentTransfer,
    StudentEdit,
    StudentFilters
)
from src.core.dependencies import StudentServiceDep, StudentFiltersDep


router = APIRouter(
    prefix="/students",
    tags=["students"]
)


@router.get("", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
async def get_all(filters: StudentFiltersDep, service: StudentServiceDep):
    return await service.list(filters=filters)


@router.get("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: StudentServiceDep):
    return await service.get(id=id)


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
async def expel(id: uuid.UUID, service: StudentServiceDep, bg: BackgroundTasks):
    result = await service.expel(id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.patch("/{id}", response_model=StudentResponse, status_code=status.HTTP_202_ACCEPTED)
async def edit(payload: StudentEdit, id: uuid.UUID, service: StudentServiceDep):
    return await service.edit(payload=payload, id=id)

import uuid

from fastapi import APIRouter, BackgroundTasks, status

from backend.core.dependencies import StudentServiceDep
from backend.core.infrastructure.balance import run_balancing
from backend.schemas import (
    StudentEdit,
    StudentEnroll,
    StudentResponse,
    StudentWithGrades,
)

router = APIRouter(
    prefix="/students",
    tags=["students"]
)


@router.get("", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
async def get_all(
        service: StudentServiceDep,
        department_id: uuid.UUID | None = None,
        group_id: uuid.UUID | None = None
):
    return await service.list(
        department_id=department_id,
        group_id=group_id
    )


@router.get("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: StudentServiceDep):
    return await service.get(id=id)


@router.get("/{id}/grades", response_model=StudentWithGrades, status_code=status.HTTP_200_OK)
async def get_with_grades(id: uuid.UUID, service: StudentServiceDep):
    return await service.get_with_grades(id=id)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def enroll(payload: StudentEnroll, service: StudentServiceDep, bg: BackgroundTasks):
    result = await service.enroll(payload=payload)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.post("/{id}/transfer", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def transfer(new_department_id: uuid.UUID, id: uuid.UUID, service: StudentServiceDep, bg: BackgroundTasks):
    result= await service.transfer(new_department_id=new_department_id, id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def expel(id: uuid.UUID, service: StudentServiceDep, bg: BackgroundTasks):
    result = await service.expel(id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.patch("/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
async def edit(payload: StudentEdit, id: uuid.UUID, service: StudentServiceDep):
    return await service.edit(payload=payload, id=id)

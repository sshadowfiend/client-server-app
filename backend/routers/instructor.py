import uuid

from fastapi import APIRouter, BackgroundTasks, status

from backend.core.dependencies import InstructorServiceDep
from backend.core.infrastructure.balance import run_balancing
from backend.schemas import InstructorEdit, InstructorEmploy, InstructorResponse

router = APIRouter(
    prefix="/instructors",
    tags=["instructors"]
)

@router.get("", response_model=list[InstructorResponse], status_code=status.HTTP_200_OK)
async def get_all(service: InstructorServiceDep, department_id: uuid.UUID | None = None):
    return await service.list(department_id=department_id)


@router.get("/{id}", response_model=InstructorResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: InstructorServiceDep):
    return await service.get(id=id)


@router.patch("/{id}", response_model=InstructorResponse, status_code=status.HTTP_200_OK)
async def edit(id: uuid.UUID, payload: InstructorEdit, service: InstructorServiceDep):
    return await service.edit(id=id, payload=payload)


@router.post("", response_model=InstructorResponse, status_code=status.HTTP_201_CREATED)
async def employ(payload: InstructorEmploy, service: InstructorServiceDep, bg: BackgroundTasks):
    result = await service.employ(payload=payload)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.post("/{id}/transfer", response_model=InstructorResponse, status_code=status.HTTP_201_CREATED)
async def transfer(new_department_id: uuid.UUID, id: uuid.UUID, service: InstructorServiceDep, bg: BackgroundTasks):
    result = await service.transfer(new_department_id=new_department_id, id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def hire(id: uuid.UUID, service: InstructorServiceDep, bg: BackgroundTasks):
    result = await service.hire(id=id)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response

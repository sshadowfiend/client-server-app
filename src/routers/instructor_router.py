from typing import List

from fastapi import APIRouter, status, BackgroundTasks

from src.schemas import InstructorResponse, InstructorEmploy
from src.core.dependencies import InstructorServiceDep
from src.core.infrastructure.balance import run_balancing

router = APIRouter(
    prefix="/instructors",
    tags=["instructors"]
)

@router.get("", response_model=List[InstructorResponse], status_code=status.HTTP_200_OK)
async def get_all(service: InstructorServiceDep):
    return await service.list()


@router.post("", response_model=InstructorResponse, status_code=status.HTTP_201_CREATED)
async def employ(payload: InstructorEmploy, service: InstructorServiceDep, bg: BackgroundTasks):
    result = await service.employ(payload=payload)
    bg.add_task(run_balancing, result.affected_deps)
    return result.response

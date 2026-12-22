import uuid

from fastapi import APIRouter, status

from backend.core.dependencies import DepartmentServiceDep
from backend.schemas import DepartmentResponse

router = APIRouter(
    prefix="/departments",
    tags=["departments"]
)


@router.get("", response_model=list[DepartmentResponse], status_code=status.HTTP_200_OK)
async def get_all(service: DepartmentServiceDep):
    return await service.list()


@router.get("/{id}", response_model=DepartmentResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: DepartmentServiceDep):
    return await service.get(id=id)

import uuid

from fastapi import APIRouter, status
from backend.core.dependencies import GroupServiceDep
from backend.schemas import GroupResponse

router = APIRouter(
    prefix="/groups",
    tags=["groups"]
)


@router.get("", response_model=list[GroupResponse], status_code=status.HTTP_200_OK)
async def get_all(service: GroupServiceDep):
    return await service.list()


@router.get("/{id}", response_model=GroupResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: GroupServiceDep):
    return await service.get(id=id)

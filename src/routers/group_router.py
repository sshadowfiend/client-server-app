import uuid
from typing import List

from fastapi import APIRouter, status
from src.core.dependencies import GroupServiceDep
from src.schemas import GroupResponse


router = APIRouter(
    prefix="/groups",
    tags=["groups"]
)


@router.get("", response_model=List[GroupResponse], status_code=status.HTTP_200_OK)
async def get_all(service: GroupServiceDep):
    return await service.list()


@router.get("/{id}", response_model=GroupResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: GroupServiceDep):
    return await service.get(id=id)

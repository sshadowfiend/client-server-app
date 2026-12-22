import uuid
from typing import List

from fastapi import APIRouter, status
from src.core.dependencies import GradeServiceDep
from src.schemas import GradeResponse, GradeAssign, GradeEdit


router = APIRouter(
    prefix="/grades",
    tags=["grades"]
)


@router.get("/{id}", response_model=GradeResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: GradeServiceDep):
    return await service.get(id=id)


@router.post("", response_model=GradeResponse, status_code=status.HTTP_201_CREATED)
async def assign(payload:GradeAssign, service: GradeServiceDep):
    return await service.assign(payload=payload)


@router.patch("/{id}", response_model=GradeResponse, status_code=status.HTTP_200_OK)
async def edit(id: uuid.UUID, payload: GradeEdit, service: GradeServiceDep):
    return await service.edit(id=id, payload=payload)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(id: uuid.UUID, service: GradeServiceDep):
    await service.delete(id=id)

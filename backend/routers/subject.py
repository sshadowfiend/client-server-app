import uuid

from fastapi import APIRouter, status

from backend.core.dependencies import SubjectServiceDep
from backend.schemas import SubjectResponse

router = APIRouter(
    prefix="/subjects",
    tags=["subjects"]
)


@router.get("", response_model=list[SubjectResponse], status_code=status.HTTP_200_OK)
async def get_all(service: SubjectServiceDep):
    return await service.list()


@router.get("/{id}", response_model=SubjectResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: uuid.UUID, service: SubjectServiceDep):
    return await service.get(id=id)

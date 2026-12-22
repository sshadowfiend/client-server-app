from typing import Annotated

from fastapi import Depends

from backend.services import GroupService

from .session import SessionDep


async def get_group_service(db: SessionDep) -> GroupService:
    return GroupService(db=db)


GroupServiceDep = Annotated[GroupService, Depends(get_group_service)]

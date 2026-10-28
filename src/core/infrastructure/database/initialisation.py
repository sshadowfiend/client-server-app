from .base_model import BaseModel
from .engine import engine


async def init_db():
    async with engine.begin() as conn:
        #await conn.run_sync(BaseModel.metadata.drop_all)
        await conn.run_sync(BaseModel.metadata.create_all)

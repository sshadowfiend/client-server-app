from sqlalchemy.ext.asyncio import create_async_engine

from backend.core.config import settings

engine = create_async_engine(settings.ASYNC_DB_URL, echo=False)

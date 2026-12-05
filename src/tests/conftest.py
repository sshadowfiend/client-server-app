from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated

import pytest
from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.core.config import settings
from src.main import app

engine = create_async_engine(url=settings.TEST_DB_URL)

TestSession = async_sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@asynccontextmanager
async def test_session_context_manager() -> AsyncGenerator[AsyncSession]:
    async with TestSession() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def get_test_session() -> AsyncGenerator[AsyncSession]:
    async with test_session_context_manager() as session:
        yield session


@pytest.fixture()
def test_db(session: Annotated[AsyncSession, Depends(get_test_session)]):
    return session


@pytest.fixture()
def test_client():
    return TestClient(app)


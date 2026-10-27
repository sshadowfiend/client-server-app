import pytest
from httpx import AsyncClient, ASGITransport
from src.main import app
from sqlalchemy.ext.asyncio import AsyncSession


async def test_student_list(test_db: AsyncSession):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/students")
    assert response.status_code == 200
import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.asyncio
async def test_create_user():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/users/", json={"username": "admin", "password": "password"})
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "admin"
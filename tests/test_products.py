import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.asyncio
async def test_add_and_list_product():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/products/", json={"name": "TestProduct", "price": 10.5, "quantity": 5})
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "TestProduct"

        response = await ac.get("/products/")
        products = response.json()
        assert any(p["name"] == "TestProduct" for p in products)
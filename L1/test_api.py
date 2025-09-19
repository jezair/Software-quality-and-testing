import pytest
from httpx import AsyncClient, ASGITransport
import good
import bad


@pytest.mark.asyncio
async def test_good_user():
    transport = ASGITransport(app=good.app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/user")

    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "john_doe"
    assert data["age"] == 30
    assert data["email"] == "john@example.com"


@pytest.mark.asyncio
async def test_bad_user():
    transport = ASGITransport(app=bad.app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/user")

    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "john_doe"
    assert data["age"] == 30
    assert data["email"] == "john@example.com"




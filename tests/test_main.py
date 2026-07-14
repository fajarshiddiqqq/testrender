import asyncio

import httpx

from app.main import app


async def get(path):
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://testserver",
    ) as client:
        return await client.get(path)


def test_read_root():
    response = asyncio.run(get("/"))

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_health_check():
    response = asyncio.run(get("/health"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

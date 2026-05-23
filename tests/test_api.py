from uuid import uuid4

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app


def test_health_check():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_countries():
    with TestClient(app) as client:
        response = client.get("/countries")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert data["total"] >= 1


def test_search_country():
    with TestClient(app) as client:
        response = client.get("/countries?search=Uzbekistan")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 1
    assert any(item["name"] == "Uzbekistan" for item in data["items"])


def test_stats():
    with TestClient(app) as client:
        response = client.get("/countries/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["total_countries"] >= 1


def test_create_country_requires_api_key():
    payload = {
        "name": "Testland",
        "capital": "Test City",
        "region": "Test Region",
        "subregion": "Test Subregion",
        "population": 1000,
        "area_km2": 10.5,
        "currency": "TST",
        "language": "Testish",
    }
    with TestClient(app) as client:
        response = client.post("/countries", json=payload)
    assert response.status_code == 401


def test_create_country_with_api_key():
    payload = {
        "name": f"Testland {uuid4()}",
        "capital": "Test City",
        "region": "Test Region",
        "subregion": "Test Subregion",
        "population": 1000,
        "area_km2": 10.5,
        "currency": "TST",
        "language": "Testish",
    }
    with TestClient(app) as client:
        response = client.post("/countries", json=payload, headers={"x-api-key": settings.api_key})
    assert response.status_code == 201
    assert response.json()["capital"] == "Test City"

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.models import Pereval
from app.schemas.pereval import PerevalCreate

client = TestClient(app)

test_pereval_data = {
    "beauty_title": "Test Pass",
    "title": "Test Mountain Pass",
    "user": {
        "email": "test@example.com",
        "fam": "Testov",
        "name": "Test",
        "phone": "+79001234567"
    },
    "coords": {
        "latitude": "45.0000",
        "longitude": "90.0000",
        "height": "1000"
    },
    "level": {
        "winter": "1A",
        "summer": "1B"
    }
}

def test_create_pereval():
    response = client.post("/submitData/", json=test_pereval_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Mountain Pass"
    assert data["status"] == "new"
    return data["id"]

def test_get_pereval():
    pereval_id = test_create_pereval()
    response = client.get(f"/submitData/{pereval_id}")
    assert response.status_code == 200
    assert response.json()["id"] == pereval_id

def test_update_pereval():
    pereval_id = test_create_pereval()
    update_data = {"title": "Updated Title"}
    response = client.patch(f"/submitData/{pereval_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
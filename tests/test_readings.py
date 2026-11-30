from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_create_reading():
    response = client.post(
        "/readings",
        json={
            "sensor_id": "test-01",
            "value": 1,
            "unit": "bar",
            "machine_id": "8AAA",
        },
    )

    assert response.status_code == 201

    data = response.json()
    assert data["id"] == 1
    assert data["sensor_id"] == "test-01"
    assert data["value"] == 1
    assert data["unit"] == "bar"
    assert data["machine_id"] == "8AAA"
    assert "created_at" in data

def test_get_reading_by_id():
    create_response = client.post("/readings", json={
                "sensor_id": "test-01",
                "value": 1,
                "unit": "bar",
                "machine_id": "8AAA",
            })
    reading_id = create_response.json()["id"]

    response = client.get(f'/readings/{reading_id}')
    print(response)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == reading_id
    assert data["value"] == 1
    assert data["unit"] == "bar"
    assert data["machine_id"] == "8AAA"

def test_get_reading_not_found():
    response = client.get("/readings/99")
    assert response.status_code == 404
    assert response.json()['detail'] == "Reading not found"


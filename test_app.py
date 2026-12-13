from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "title": "Learn Git", "completed": True},
        {"id": 2, "title": "Learn CI/CD", "completed": False},
        {"id": 3, "title": "Learn Docker", "completed": False}
    ]
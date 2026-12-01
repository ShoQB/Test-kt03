import pytest
from base_client import APIClient

client = APIClient()
test_username = "testuser_kt3"

def test_create_user():
    payload = {
        "id": 1,
        "username": test_username,
        "firstName": "Test",
        "lastName": "User",
        "email": "test@example.com",
        "password": "password123",
        "phone": "1234567890",
        "userStatus": 1
    }
    response = client.post("/user", json=payload)
    assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

def test_get_user():
    response = client.get(f"/user/{test_username}")
    assert response.status_code == 200
    assert response.json()["username"] == test_username

def test_update_user():
    payload = {
        "id": 1,
        "username": test_username,
        "firstName": "Updated",
        "lastName": "User",
        "email": "updated@example.com",
        "password": "newpassword",
        "phone": "0987654321",
        "userStatus": 0
    }
    response = client.put(f"/user/{test_username}", json=payload)
    assert response.status_code == 200

def test_delete_user():
    response = client.delete(f"/user/{test_username}")
    assert response.status_code == 200
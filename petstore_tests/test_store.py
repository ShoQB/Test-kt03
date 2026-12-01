import pytest
from base_client import APIClient

client = APIClient()
test_order_id = 1

def test_place_order():
    payload = {
        "id": test_order_id,
        "petId": 1,
        "quantity": 1,
        "shipDate": "2026-12-01T10:00:00.000Z",
        "status": "placed",
        "complete": False
    }
    response = client.post("/store/order", json=payload)
    assert response.status_code == 200
    assert response.json()["id"] == test_order_id

def test_get_order_by_id():
    response = client.get(f"/store/order/{test_order_id}")
    assert response.status_code == 200
    assert response.json()["id"] == test_order_id

def test_get_inventory():
    response = client.get("/store/inventory")
    assert response.status_code == 200
    assert isinstance(response.json(), dict)

def test_delete_order():
    response = client.delete(f"/store/order/{test_order_id}")
    assert response.status_code == 200
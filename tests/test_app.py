import pytest

import app as employee_app


@pytest.fixture()
def client():
    employee_app.app.config["TESTING"] = True
    employee_app.employees[:] = [
        {"id": 1, "name": "Asha", "role": "Developer", "department": "Engineering"},
        {"id": 2, "name": "Rahul", "role": "Tester", "department": "Quality"},
    ]
    employee_app.next_employee_id = 3

    with employee_app.app.test_client() as test_client:
        yield test_client


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_list_employees(client):
    response = client.get("/api/employees")
    assert response.status_code == 200
    assert response.get_json()["count"] == 2


def test_get_employee_not_found(client):
    response = client.get("/api/employees/999")
    assert response.status_code == 404


def test_create_employee(client):
    response = client.post(
        "/api/employees",
        json={
            "name": "Nayeem",
            "role": "Technical Lead",
            "department": "Engineering",
        },
    )
    assert response.status_code == 201
    assert response.get_json()["data"]["id"] == 3


def test_create_employee_rejects_missing_fields(client):
    response = client.post("/api/employees", json={"name": "Nayeem"})
    assert response.status_code == 400


def test_update_employee(client):
    response = client.put(
        "/api/employees/1",
        json={"role": "Senior Developer"},
    )
    assert response.status_code == 200
    assert response.get_json()["data"]["role"] == "Senior Developer"


def test_delete_employee(client):
    response = client.delete("/api/employees/2")
    assert response.status_code == 200
    assert client.get("/api/employees/2").status_code == 404

"""Employee API tests."""


def test_create_employee(client):
    """POST /api/employees creates an employee."""
    payload = {
        "employee_id": "EMP001",
        "full_name": "John Doe",
        "email": "john@example.com",
        "department": "Engineering",
    }
    response = client.post("/api/employees", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["employee_id"] == "EMP001"
    assert data["full_name"] == "John Doe"
    assert data["email"] == "john@example.com"
    assert data["department"] == "Engineering"
    assert "id" in data
    assert "created_at" in data


def test_create_employee_duplicate_id(client):
    """POST /api/employees with duplicate employee_id returns 409."""
    payload = {
        "employee_id": "EMP002",
        "full_name": "Jane",
        "email": "jane@example.com",
        "department": "HR",
    }
    client.post("/api/employees", json=payload)
    response = client.post("/api/employees", json=payload)
    assert response.status_code == 409
    detail = response.json()["detail"].lower()
    assert "already exists" in detail or "duplicate" in detail or "conflict" in detail


def test_list_employees_empty(client):
    """GET /api/employees returns empty list when no employees."""
    response = client.get("/api/employees")
    assert response.status_code == 200
    assert response.json() == {"employees": []}


def test_list_employees(client):
    """GET /api/employees returns created employees."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP003",
            "full_name": "Alice",
            "email": "alice@example.com",
            "department": "Sales",
        },
    )
    response = client.get("/api/employees")
    assert response.status_code == 200
    data = response.json()
    assert len(data["employees"]) == 1
    assert data["employees"][0]["employee_id"] == "EMP003"


def test_delete_employee(client):
    """DELETE /api/employees/{id} removes employee."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP004",
            "full_name": "Bob",
            "email": "bob@example.com",
            "department": "IT",
        },
    )
    response = client.delete("/api/employees/EMP004")
    assert response.status_code == 204
    list_resp = client.get("/api/employees")
    assert len(list_resp.json()["employees"]) == 0


def test_delete_employee_not_found(client):
    """DELETE /api/employees/{id} with unknown id returns 404."""
    response = client.delete("/api/employees/NONEXISTENT")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_get_employee_attendance_empty(client):
    """GET /api/employees/{id}/attendance returns empty when no records."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP005",
            "full_name": "Carol",
            "email": "carol@example.com",
            "department": "Ops",
        },
    )
    response = client.get("/api/employees/EMP005/attendance")
    assert response.status_code == 200
    assert response.json() == {"attendance": []}


def test_get_employee_attendance_not_found(client):
    """GET /api/employees/{id}/attendance with unknown id returns 404."""
    response = client.get("/api/employees/NONEXISTENT/attendance")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_create_employee_invalid_email(client):
    """POST /api/employees with invalid email returns 422."""
    payload = {
        "employee_id": "EMP009",
        "full_name": "Test",
        "email": "not-an-email",
        "department": "X",
    }
    response = client.post("/api/employees", json=payload)
    assert response.status_code == 422

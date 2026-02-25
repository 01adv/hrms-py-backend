"""Attendance API tests."""


def test_mark_attendance(client):
    """POST /api/attendance marks attendance for an employee."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP006",
            "full_name": "Dave",
            "email": "dave@example.com",
            "department": "Eng",
        },
    )
    payload = {"employee_id": "EMP006", "date": "2025-02-26", "status": "Present"}
    response = client.post("/api/attendance", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["employee_id"] == "EMP006"
    assert data["date"] == "2025-02-26"
    assert data["status"] == "Present"
    assert "id" in data


def test_mark_attendance_employee_not_found(client):
    """POST /api/attendance for unknown employee returns 404."""
    payload = {"employee_id": "NONEXISTENT", "date": "2025-02-26", "status": "Present"}
    response = client.post("/api/attendance", json=payload)
    assert response.status_code == 404


def test_mark_attendance_duplicate_date(client):
    """POST /api/attendance for same employee+date returns 409."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP007",
            "full_name": "Eve",
            "email": "eve@example.com",
            "department": "HR",
        },
    )
    payload = {"employee_id": "EMP007", "date": "2025-02-26", "status": "Present"}
    client.post("/api/attendance", json=payload)
    response = client.post("/api/attendance", json=payload)
    assert response.status_code == 409
    detail = response.json()["detail"].lower()
    assert "already recorded" in detail or "duplicate" in detail or "conflict" in detail


def test_list_attendance_after_marking(client):
    """GET /api/employees/{id}/attendance returns records in date desc order."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP008",
            "full_name": "Frank",
            "email": "frank@example.com",
            "department": "Sales",
        },
    )
    client.post(
        "/api/attendance",
        json={"employee_id": "EMP008", "date": "2025-02-25", "status": "Present"},
    )
    client.post(
        "/api/attendance",
        json={"employee_id": "EMP008", "date": "2025-02-24", "status": "Absent"},
    )
    response = client.get("/api/employees/EMP008/attendance")
    assert response.status_code == 200
    att = response.json()["attendance"]
    assert len(att) == 2
    assert att[0]["date"] == "2025-02-25" and att[0]["status"] == "Present"
    assert att[1]["date"] == "2025-02-24" and att[1]["status"] == "Absent"


def test_mark_attendance_invalid_status(client):
    """POST /api/attendance with invalid status returns 422."""
    client.post(
        "/api/employees",
        json={
            "employee_id": "EMP010",
            "full_name": "Test",
            "email": "test@example.com",
            "department": "X",
        },
    )
    payload = {"employee_id": "EMP010", "date": "2025-02-26", "status": "Invalid"}
    response = client.post("/api/attendance", json=payload)
    assert response.status_code == 422

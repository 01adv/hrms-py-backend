# 2. API Development (Completed)

REST API for Employee and Attendance management.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/employees` | Create employee |
| GET | `/api/employees` | List all employees |
| DELETE | `/api/employees/{employee_id}` | Delete employee |
| GET | `/api/employees/{employee_id}/attendance` | List attendance for employee |
| POST | `/api/attendance` | Mark attendance |
| GET | `/api/stats` | Dashboard stats (counts) |

## Request / Response Shapes

### POST /api/employees

**Request**
```json
{
  "employee_id": "EMP001",
  "full_name": "John Doe",
  "email": "john@example.com",
  "department": "Engineering"
}
```

**Response (201)**
```json
{
  "id": "uuid",
  "employee_id": "EMP001",
  "full_name": "John Doe",
  "email": "john@example.com",
  "department": "Engineering",
  "created_at": "2025-02-25T12:00:00Z"
}
```

### GET /api/employees

**Response (200)**
```json
{
  "employees": [
    {
      "id": "uuid",
      "employee_id": "EMP001",
      "full_name": "John Doe",
      "email": "john@example.com",
      "department": "Engineering",
      "created_at": "2025-02-25T12:00:00Z"
    }
  ]
}
```

### DELETE /api/employees/{employee_id}

**Response (204)** – No body.

### GET /api/employees/{employee_id}/attendance

**Response (200)**
```json
{
  "attendance": [
    {
      "id": "uuid",
      "employee_id": "EMP001",
      "date": "2025-02-25",
      "status": "Present",
      "created_at": "2025-02-25T12:00:00Z"
    }
  ]
}
```

### POST /api/attendance

**Request**
```json
{
  "employee_id": "EMP001",
  "date": "2025-02-25",
  "status": "Present"
}
```

`status` must be `"Present"` or `"Absent"`.

**Response (201)**
```json
{
  "id": "uuid",
  "employee_id": "EMP001",
  "date": "2025-02-25",
  "status": "Present",
  "created_at": "2025-02-25T12:00:00Z"
}
```

### GET /api/stats

**Response (200)**
```json
{
  "total_employees": 10,
  "today_present": 7,
  "today_absent": 2,
  "today_not_marked": 1,
  "total_present_days": 45
}
```

## Error Codes

| Code | Condition |
|------|-----------|
| 404 | Employee not found (DELETE, GET attendance, POST attendance with invalid employee_id) |
| 409 | Duplicate employee_id (POST employees) |
| 409 | Duplicate attendance for same employee+date (POST attendance) |
| 422 | Validation error (missing/invalid fields, invalid email, invalid status) |

**Error response shape**
```json
{
  "detail": "Employee with this ID already exists"
}
```

## Validation

- **Employee**: `employee_id`, `full_name`, `email`, `department` required; `email` must be valid format.
- **Attendance**: `employee_id`, `date`, `status` required; `status` must be `"Present"` or `"Absent"`.

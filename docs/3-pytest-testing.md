# 3. Pytest Testing (Completed)

API tests using pytest and FastAPI's TestClient.

## Stack

| Component | Choice |
|-----------|--------|
| Test framework | pytest 8.x |
| HTTP client | httpx (via FastAPI TestClient) |
| DB for tests | PostgreSQL (same as prod; use `DATABASE_URL_TEST` for isolation) |
| Schema creation | `Base.metadata.create_all()` (no migrations in test) |

## Directory Layout

```
py-backend/
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Fixtures: engine, db_session, app, client
│   ├── test_health.py
│   ├── test_employees.py
│   └── test_attendance.py
├── pytest.ini
└── requirements-dev.txt     # pytest, httpx, ruff
```

## Configuration

- **DATABASE_URL** – Used when `DATABASE_URL_TEST` is not set.
- **DATABASE_URL_TEST** – Optional. Use a separate test database to avoid affecting dev data.
- **load_dotenv()** – Conftest loads `.env` so variables are available to tests.

Add `extra="ignore"` to `Settings` in `app/core/config.py` so `DATABASE_URL_TEST` in `.env` does not cause validation errors.

## Fixtures

| Fixture | Scope | Description |
|---------|-------|-------------|
| `engine` | session | Creates test DB engine, runs `create_all()`, drops tables on teardown |
| `db_session` | function | Fresh session per test; transaction rollback for isolation |
| `app` | function | FastAPI app with `get_db` overridden to use `db_session` |
| `client` | function | `TestClient(app)` for HTTP requests |

## Test Coverage

### Health

| Test | Description |
|------|-------------|
| `test_health_check` | GET /health returns 200 and `{"status":"ok"}` |

### Employees

| Test | Description |
|------|-------------|
| `test_create_employee` | POST creates employee, returns 201 with correct fields |
| `test_create_employee_duplicate_id` | Duplicate employee_id returns 409 |
| `test_list_employees_empty` | GET returns empty list when no employees |
| `test_list_employees` | GET returns created employees |
| `test_delete_employee` | DELETE removes employee, returns 204 |
| `test_delete_employee_not_found` | DELETE unknown id returns 404 |
| `test_get_employee_attendance_empty` | GET attendance returns empty when no records |
| `test_get_employee_attendance_not_found` | GET attendance for unknown employee returns 404 |
| `test_create_employee_invalid_email` | Invalid email returns 422 |

### Attendance

| Test | Description |
|------|-------------|
| `test_mark_attendance` | POST marks attendance, returns 201 |
| `test_mark_attendance_employee_not_found` | Unknown employee returns 404 |
| `test_mark_attendance_duplicate_date` | Same employee+date returns 409 |
| `test_list_attendance_after_marking` | GET returns records in date-desc order |
| `test_mark_attendance_invalid_status` | Invalid status returns 422 |

## Commands

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run all tests (uses DATABASE_URL or DATABASE_URL_TEST from .env)
pytest

# Verbose output
pytest -v

# Run specific test file
pytest tests/test_employees.py

# Run specific test
pytest tests/test_employees.py::test_create_employee
```

## Notes

- No migrations are run for tests; `create_all()` builds the schema from models.
- Duplicate constraint tests use relaxed assertions (accept "already exists", "already recorded", or generic "conflict"/"duplicate") for compatibility across DB setups.
- For a fresh test schema, use a new database or ensure `drop_all()` runs (session-scoped engine teardown).

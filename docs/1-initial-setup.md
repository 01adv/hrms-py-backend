# 1. Initial Setup (Completed)

This document records what was implemented in the initial backend scaffold phase.

## Goal

Stand up a runnable FastAPI backend with PostgreSQL (Neon), SQLAlchemy 2.x (sync), Alembic migrations, and a project structure ready for Employee and Attendance API development.

## Stack

| Component | Choice |
|-----------|--------|
| Framework | FastAPI + Uvicorn |
| Database | PostgreSQL (Neon hosted) |
| ORM | SQLAlchemy 2.x (sync) |
| Migrations | Alembic |
| Driver | psycopg (psycopg3) |
| Attendance duplicates | 409 Conflict via `UNIQUE(employee_id, date)` |

## Directory Layout

```
py-backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, CORS, router wiring
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py            # Pydantic settings (DATABASE_URL, CORS_ORIGINS)
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py              # SQLAlchemy DeclarativeBase
│   │   └── session.py           # Engine, SessionLocal, get_db dependency
│   ├── models/
│   │   ├── __init__.py
│   │   ├── employee.py          # Employee SQLAlchemy model
│   │   └── attendance.py        # Attendance SQLAlchemy model
│   └── api/
│       ├── __init__.py
│       ├── router.py            # API router aggregator
│       └── routes/
│           ├── __init__.py
│           ├── health.py        # GET /health
│           ├── employees.py    # Router skeleton (endpoints next phase)
│           └── attendance.py   # Router skeleton (endpoints next phase)
├── alembic/
│   ├── env.py                  # Wired to Base.metadata, DATABASE_URL from env
│   ├── script.py.mako
│   ├── README
│   └── versions/
│       └── 001_initial_schema.py
├── alembic.ini
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .gitignore
└── README.md
```

## Database Schema

### `employees`

| Column       | Type              | Constraints                    |
|-------------|-------------------|--------------------------------|
| id          | UUID              | PK, default `gen_random_uuid()` |
| employee_id | VARCHAR(255)      | UNIQUE, NOT NULL               |
| full_name   | VARCHAR(255)      | NOT NULL                       |
| email       | VARCHAR(255)      | NOT NULL                       |
| department  | VARCHAR(255)      | NOT NULL                       |
| created_at  | TIMESTAMP(tz)     | NOT NULL, default `now()`      |

### `attendance`

| Column      | Type          | Constraints                    |
|-------------|---------------|--------------------------------|
| id          | UUID          | PK, default `gen_random_uuid()` |
| employee_id | VARCHAR(255)  | FK → employees.employee_id, ON DELETE CASCADE |
| date        | DATE          | NOT NULL                       |
| status      | VARCHAR(50)   | NOT NULL                       |
| created_at  | TIMESTAMP(tz) | NOT NULL, default `now()`      |
| —           | —             | UNIQUE(employee_id, date)      |

## Configuration

- **DATABASE_URL** (required): PostgreSQL connection string, e.g. `postgresql+psycopg://user:pass@host/db?sslmode=require`
- **CORS_ORIGINS** (optional): Comma-separated origins, default `http://localhost:3000`
- **APP_ENV** (optional): `dev` | `staging` | `prod`, default `dev`

## Endpoints (Current)

| Method | Path     | Description        |
|--------|----------|--------------------|
| GET    | /health  | Health check       |
| —      | /api/... | Employees, attendance (next phase) |

## Commands to Run

```bash
# 1. Create venv and install deps
cd py-backend
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env and set DATABASE_URL (Neon connection string)

# 3. Run migrations
alembic upgrade head

# 4. Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 5. Verify
curl http://localhost:8000/health   # → {"status":"ok"}
```

## Dependencies

**Runtime** (`requirements.txt`): FastAPI, Uvicorn, SQLAlchemy, Alembic, psycopg, pydantic-settings, python-dotenv

**Dev** (`requirements-dev.txt`): ruff, pytest (plus runtime)

## Next Phase

Implement REST endpoints for:

- **Employees**: POST (create), GET (list), DELETE (by employee_id)
- **Attendance**: POST (mark), GET (per employee)
- **Validation**: Pydantic schemas, email format, status enum
- **Error handling**: 409 on duplicates, 404 on not found

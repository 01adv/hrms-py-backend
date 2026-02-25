# HRMS Lite – Python Backend

FastAPI backend for the HRMS Lite application. Uses PostgreSQL (Neon), SQLAlchemy 2.x (sync), and Alembic for migrations.

## Tech stack

- **Framework**: FastAPI + Uvicorn
- **ORM**: SQLAlchemy 2.x (sync)
- **Migrations**: Alembic
- **Database**: PostgreSQL (psycopg3), e.g. Neon

## Local setup

### 1. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

Copy `.env.example` to `.env` and set your values:

```bash
cp .env.example .env
```

Required:

- `DATABASE_URL` – PostgreSQL connection string (e.g. Neon), e.g. `postgresql+psycopg://user:pass@host/db?sslmode=require`
- `CORS_ORIGINS` – Comma-separated origins (default: `http://localhost:3000`)

### 4. Run migrations

```bash
alembic upgrade head
```

### 5. (Optional) Seed dummy data

```bash
python -m scripts.seed
```

Seeds 10 employees and 7 days of attendance per employee.

### 6. Start the server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API base URL: `http://localhost:8000`

- Health check: `GET /health`
- API routes: `GET /api/...` (employees, attendance)

### 7. Run tests

```bash
pip install -r requirements-dev.txt
pytest
```

Tests use `DATABASE_URL` by default. For a separate test database, add `DATABASE_URL_TEST` to `.env` or export it:

```bash
export DATABASE_URL_TEST="postgresql+psycopg://user:pass@host/test_db?sslmode=require"
pytest
```

See [docs/3-pytest-testing.md](docs/3-pytest-testing.md) for fixture details, coverage, and commands.

## Documentation

- [1. Initial Setup](docs/1-initial-setup.md) – Project scaffold, schema, config
- [2. API Development](docs/2-api-development.md) – REST endpoints, request/response shapes
- [3. Pytest Testing](docs/3-pytest-testing.md) – Test setup, fixtures, coverage

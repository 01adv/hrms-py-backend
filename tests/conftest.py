"""Pytest fixtures for API tests."""

import os
from dotenv import load_dotenv
load_dotenv()

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.db.base import Base
from app.db.session import get_db
from app.main import create_app

# Import models so they register with Base.metadata
from app.models.employee import Employee  # noqa: F401
from app.models.attendance import Attendance  # noqa: F401


@pytest.fixture(scope="session")
def engine():
    """Create test engine. Use DATABASE_URL_TEST if set, else DATABASE_URL."""
    url = os.environ.get("DATABASE_URL_TEST") or os.environ.get("DATABASE_URL")
    if not url:
        pytest.skip("DATABASE_URL or DATABASE_URL_TEST must be set for tests")
    eng = create_engine(url, pool_pre_ping=True)
    Base.metadata.create_all(bind=eng)
    yield eng
    Base.metadata.drop_all(bind=eng)


@pytest.fixture(scope="function")
def db_session(engine):
    """Fresh DB session per test (transaction rollback for isolation)."""
    connection = engine.connect()
    transaction = connection.begin()
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=connection)
    session = SessionLocal()
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture(scope="function")
def app(db_session):
    """FastAPI app with overridden get_db."""
    app = create_app()

    def override_get_db():
        try:
            yield db_session
        finally:
            pass  # Don't close; conftest manages lifecycle

    app.dependency_overrides[get_db] = override_get_db
    return app


@pytest.fixture(scope="function")
def client(app):
    """Test client for making HTTP requests."""
    return TestClient(app)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.core.error_handlers import integrity_error_handler
from app.api.router import api_router
from app.api.routes import health


def create_app() -> FastAPI:
    app = FastAPI(
        title="HRMS Lite API",
        description="Lightweight Human Resource Management System",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_exception_handler(IntegrityError, integrity_error_handler)

    app.include_router(health.router)
    app.include_router(api_router, prefix="/api")

    return app


app = create_app()

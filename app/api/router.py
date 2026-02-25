from fastapi import APIRouter

from app.api.routes import employees, attendance, stats

api_router = APIRouter()

api_router.include_router(employees.router, prefix="/employees", tags=["employees"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["attendance"])
api_router.include_router(stats.router, prefix="/stats", tags=["stats"])

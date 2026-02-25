"""Stats API for dashboard summary."""

from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.employee import Employee
from app.models.attendance import Attendance
from app.schemas.stats import StatsResponse

router = APIRouter()


@router.get("", response_model=StatsResponse)
def get_stats(db: Session = Depends(get_db)) -> StatsResponse:
    """Return dashboard stats: employee count and today's attendance summary."""
    today = datetime.now(timezone.utc).date()

    total_employees = db.query(Employee).count()

    today_records = (
        db.query(Attendance.employee_id, Attendance.status)
        .filter(Attendance.date == today)
        .all()
    )
    today_present = sum(1 for _, s in today_records if s.lower() == "present")
    today_absent = sum(1 for _, s in today_records if s.lower() == "absent")
    today_marked_count = len(today_records)
    today_not_marked = max(0, total_employees - today_marked_count)

    total_present_days = (
        db.query(func.count(Attendance.id))
        .filter(Attendance.status == "Present")
        .scalar()
        or 0
    )

    return StatsResponse(
        total_employees=total_employees,
        today_present=today_present,
        today_absent=today_absent,
        today_not_marked=today_not_marked,
        total_present_days=total_present_days,
    )

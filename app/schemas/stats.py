"""Stats schema for dashboard summary."""

from pydantic import BaseModel


class StatsResponse(BaseModel):
    """Dashboard stats: counts for employees and today's attendance."""

    total_employees: int
    today_present: int
    today_absent: int
    today_not_marked: int
    total_present_days: int

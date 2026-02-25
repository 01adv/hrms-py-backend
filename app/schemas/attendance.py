from datetime import date, datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel


class AttendanceCreate(BaseModel):
    employee_id: str
    date: date
    status: Literal["Present", "Absent"]


class AttendanceResponse(BaseModel):
    id: UUID
    employee_id: str
    date: date
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class AttendanceListResponse(BaseModel):
    attendance: list[AttendanceResponse]

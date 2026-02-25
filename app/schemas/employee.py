from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr


class EmployeeCreate(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    department: str


class EmployeeResponse(BaseModel):
    id: UUID
    employee_id: str
    full_name: str
    email: str
    department: str
    created_at: datetime

    model_config = {"from_attributes": True}


class EmployeeListItemResponse(EmployeeResponse):
    """Employee with current day attendance status for list endpoint."""

    today_status: Optional[Literal["present", "absent"]] = None


class EmployeeListResponse(BaseModel):
    employees: list[EmployeeListItemResponse]

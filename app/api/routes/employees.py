from datetime import date, datetime, timezone

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.employee import Employee
from app.models.attendance import Attendance
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeListResponse,
    EmployeeListItemResponse,
)
from app.schemas.attendance import AttendanceListResponse, AttendanceResponse

router = APIRouter()


@router.post("", response_model=EmployeeResponse, status_code=201)
def create_employee(
    payload: EmployeeCreate,
    db: Session = Depends(get_db),
) -> Employee:
    employee = Employee(
        employee_id=payload.employee_id,
        full_name=payload.full_name,
        email=payload.email,
        department=payload.department,
    )
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


@router.get("", response_model=EmployeeListResponse)
def list_employees(db: Session = Depends(get_db)) -> EmployeeListResponse:
    employees = db.query(Employee).order_by(Employee.created_at.desc()).all()
    # Use UTC date to match frontend (toISOString().slice(0,10))
    today = datetime.now(timezone.utc).date()
    today_records = (
        db.query(Attendance)
        .filter(Attendance.date == today)
        .all()
    )
    today_status_by_employee: dict[str, str] = {
        r.employee_id: r.status.lower() for r in today_records
    }
    items = []
    for e in employees:
        item = EmployeeListItemResponse.model_validate(e)
        item.today_status = today_status_by_employee.get(e.employee_id)
        items.append(item)
    return EmployeeListResponse(employees=items)


@router.delete("/{employee_id}", status_code=204)
def delete_employee(
    employee_id: str,
    db: Session = Depends(get_db),
) -> None:
    employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    db.delete(employee)
    db.commit()


@router.get("/{employee_id}/attendance", response_model=AttendanceListResponse)
def get_employee_attendance(
    employee_id: str,
    db: Session = Depends(get_db),
) -> AttendanceListResponse:
    employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    records = (
        db.query(Attendance)
        .filter(Attendance.employee_id == employee_id)
        .order_by(Attendance.date.desc())
        .all()
    )
    return AttendanceListResponse(
        attendance=[AttendanceResponse.model_validate(r) for r in records]
    )

"""Seed script for dummy employees and attendance data."""

import os
from datetime import date, datetime, timedelta, timezone

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from app.db.session import SessionLocal
from app.models.employee import Employee
from app.models.attendance import Attendance

EMPLOYEES = [
    {"employee_id": "EMP001", "full_name": "Alice Johnson", "email": "alice@example.com", "department": "Engineering"},
    {"employee_id": "EMP002", "full_name": "Bob Smith", "email": "bob@example.com", "department": "Marketing"},
    {"employee_id": "EMP003", "full_name": "Carol White", "email": "carol@example.com", "department": "HR"},
    {"employee_id": "EMP004", "full_name": "David Chen", "email": "david@example.com", "department": "Engineering"},
    {"employee_id": "EMP005", "full_name": "Eva Martinez", "email": "eva@example.com", "department": "Finance"},
    {"employee_id": "EMP006", "full_name": "Frank Wilson", "email": "frank@example.com", "department": "Operations"},
    {"employee_id": "EMP007", "full_name": "Grace Lee", "email": "grace@example.com", "department": "Engineering"},
    {"employee_id": "EMP008", "full_name": "Henry Brown", "email": "henry@example.com", "department": "Sales"},
    {"employee_id": "EMP009", "full_name": "Ivy Taylor", "email": "ivy@example.com", "department": "HR"},
    {"employee_id": "EMP010", "full_name": "Jack Davis", "email": "jack@example.com", "department": "Marketing"},
]


def seed() -> None:
    db = SessionLocal()
    try:
        db.query(Attendance).delete()
        db.query(Employee).delete()
        db.commit()

        for e in EMPLOYEES:
            emp = Employee(**e)
            db.add(emp)
        db.commit()

        # Use UTC to match frontend and list endpoint
        today = datetime.now(timezone.utc).date()
        for emp in db.query(Employee).all():
            for i in range(7):
                d = today - timedelta(days=i)
                status = "Present" if i % 3 != 0 else "Absent"
                db.add(Attendance(employee_id=emp.employee_id, date=d, status=status))
        db.commit()
        print("Seed completed successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()

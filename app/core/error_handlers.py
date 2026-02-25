from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError


def get_constraint_name(exc: IntegrityError) -> str | None:
    """Extract constraint name from PostgreSQL IntegrityError."""
    orig = getattr(exc, "orig", None)
    if orig is None:
        return None
    diag = getattr(orig, "diag", None)
    if diag is None:
        return None
    return getattr(diag, "constraint_name", None)


def get_pgcode(exc: IntegrityError) -> str | None:
    """Extract PostgreSQL error code from IntegrityError."""
    orig = getattr(exc, "orig", None)
    if orig is None:
        return None
    return getattr(orig, "pgcode", None)


async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    """Map DB IntegrityError to appropriate HTTP status and message."""
    pgcode = get_pgcode(exc)
    constraint = get_constraint_name(exc)

    # 23505 = unique_violation, 23503 = foreign_key_violation
    if pgcode == "23505":
        if constraint == "uq_employees_employee_id":
            return JSONResponse(
                status_code=409,
                content={"detail": "Employee with this ID already exists"},
            )
        if constraint == "uq_attendance_employee_date":
            return JSONResponse(
                status_code=409,
                content={
                    "detail": "Attendance already recorded for this employee on this date"
                },
            )

    if pgcode == "23503":
        # Foreign key violation - attendance references non-existent employee
        return JSONResponse(
            status_code=404,
            content={"detail": "Employee not found"},
        )

    # Fallback: generic 409
    return JSONResponse(
        status_code=409,
        content={"detail": "Conflict: duplicate or invalid data"},
    )

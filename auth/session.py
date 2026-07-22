"""Authenticated user session state."""

from dataclasses import dataclass
from datetime import datetime, timezone

from database.models import AuthenticationRecord


@dataclass
class Session:
    """Represents the user cleared to enter the biometric stage."""

    uid: str
    email: str
    employee_name: str
    department: str
    role: str
    login_time: datetime
    authenticated: bool = True

    @classmethod
    def from_record(cls, record: AuthenticationRecord) -> "Session":
        """Create a session from a verified authentication record."""
        return cls(
            uid=record.uid,
            email=record.email,
            employee_name=record.name,
            department=record.department,
            role=record.role,
            login_time=datetime.now(timezone.utc),
        )


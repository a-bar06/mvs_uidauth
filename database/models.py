"""Data models for authentication records."""

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class AuthenticationRecord:
    """A single employee's authentication metadata."""

    uid: str
    email: str
    password_hash: str
    name: str
    department: str
    role: str
    status: str

    @property
    def is_active(self) -> bool:
        """Return whether the account is eligible to authenticate."""
        return self.status.casefold() == "active"

    @classmethod
    def from_mapping(cls, item: Mapping[str, Any]) -> "AuthenticationRecord":
        """Validate and construct a record loaded from JSON."""
        required = ("uid", "email", "password_hash", "name", "department", "role", "status")
        missing = [field for field in required if not isinstance(item.get(field), str) or not item[field].strip()]
        if missing:
            raise ValueError(f"Record has missing or invalid fields: {', '.join(missing)}")
        return cls(**{field: item[field].strip() for field in required})


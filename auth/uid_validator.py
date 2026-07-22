"""Employee UID verification."""

from database.models import AuthenticationRecord


class UIDValidator:
    """Validates that a UID belongs to the logged-in account."""

    @staticmethod
    def normalize(uid: str) -> str:
        """Normalize UID input for lookup."""
        return uid.strip().upper()

    @classmethod
    def belongs_to_user(cls, uid: str, record: AuthenticationRecord) -> bool:
        """Return whether UID is the UID owned by the supplied record."""
        return cls.normalize(uid) == record.uid.upper()


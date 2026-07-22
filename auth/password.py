"""Password authentication service."""

from database.models import AuthenticationRecord
from utils.hashing import verify_password


class PasswordAuthenticator:
    """Checks a supplied password without exposing or storing plaintext."""

    @staticmethod
    def verify(record: AuthenticationRecord, password: str) -> bool:
        """Return whether *password* matches the record's stored hash."""
        return verify_password(password, record.password_hash)


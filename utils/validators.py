"""Input normalization and validation."""

import re

EMAIL_PATTERN = re.compile(r"^[A-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?(?:\.[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?)+$", re.IGNORECASE)


def normalize_email(email: str) -> str:
    """Trim whitespace and normalize email case."""
    return email.strip().casefold()


def validate_email(email: str) -> tuple[bool, str]:
    """Return whether an email has a valid, non-empty format."""
    normalized = normalize_email(email)
    if not normalized:
        return False, "Email cannot be empty."
    if not EMAIL_PATTERN.fullmatch(normalized):
        return False, "Invalid email format."
    return True, ""


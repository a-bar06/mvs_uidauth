"""PBKDF2 password hashing helpers."""

from __future__ import annotations

import base64
import hashlib
import hmac
import os

from config import PBKDF2_ITERATIONS

ALGORITHM = "sha256"
SALT_BYTES = 16


def hash_password(password: str, iterations: int = PBKDF2_ITERATIONS) -> str:
    """Return a salted PBKDF2 hash for a non-empty plaintext password."""
    if not password:
        raise ValueError("Password cannot be empty.")
    salt = os.urandom(SALT_BYTES)
    derived_key = hashlib.pbkdf2_hmac(ALGORITHM, password.encode("utf-8"), salt, iterations)
    return "$".join(("pbkdf2", ALGORITHM, str(iterations), _encode(salt), _encode(derived_key)))


def verify_password(password: str, stored_hash: str) -> bool:
    """Safely compare a plaintext password to a stored PBKDF2 hash."""
    try:
        scheme, algorithm, iterations, salt_text, expected_text = stored_hash.split("$")
        if scheme != "pbkdf2" or algorithm != ALGORITHM:
            return False
        derived_key = hashlib.pbkdf2_hmac(
            algorithm, password.encode("utf-8"), _decode(salt_text), int(iterations)
        )
        return hmac.compare_digest(derived_key, _decode(expected_text))
    except (TypeError, ValueError, AttributeError):
        return False


def _encode(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).decode("ascii")


def _decode(value: str) -> bytes:
    return base64.urlsafe_b64decode(value.encode("ascii"))


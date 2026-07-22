"""JSON-backed authentication record repository."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from config import DATABASE_PATH
from database.models import AuthenticationRecord
from utils.validators import normalize_email


class AuthenticationDatabase:
    """Loads local authentication records safely and provides lookups."""

    def __init__(self, path: Path = DATABASE_PATH) -> None:
        self._path = path
        self._records = self._load_records()

    def _load_records(self) -> list[AuthenticationRecord]:
        if not self._path.exists():
            raise RuntimeError("Authentication database is missing.")
        try:
            with self._path.open("r", encoding="utf-8") as database_file:
                data = json.load(database_file)
        except json.JSONDecodeError as error:
            raise RuntimeError("Authentication database is corrupted.") from error
        except OSError as error:
            raise RuntimeError("Authentication database could not be read.") from error
        if not isinstance(data, list):
            raise RuntimeError("Authentication database has an invalid format.")
        try:
            return [AuthenticationRecord.from_mapping(item) for item in data]
        except (AttributeError, TypeError, ValueError) as error:
            raise RuntimeError("Authentication database contains invalid records.") from error

    def find_by_email(self, email: str) -> Optional[AuthenticationRecord]:
        """Return a record matching email, if one exists."""
        normalized = normalize_email(email)
        return next((record for record in self._records if record.email.casefold() == normalized), None)

    def find_by_uid(self, uid: str) -> Optional[AuthenticationRecord]:
        """Return a record matching UID, if one exists."""
        return next((record for record in self._records if record.uid.upper() == uid.upper()), None)


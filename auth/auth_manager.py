"""Orchestrates secure login and UID verification."""

from __future__ import annotations

import logging
from typing import Optional

from auth.login import AuthenticationResult
from auth.password import PasswordAuthenticator
from auth.session import Session
from auth.uid_validator import UIDValidator
from database.database import AuthenticationDatabase
from database.models import AuthenticationRecord
from utils.validators import normalize_email, validate_email


class AuthManager:
    """Coordinates authentication records, credentials, and session state."""

    def __init__(self, database: AuthenticationDatabase, logger: logging.Logger) -> None:
        self._database = database
        self._logger = logger
        self._current_record: Optional[AuthenticationRecord] = None
        self.session: Optional[Session] = None

    def login(self, email: str, password: str) -> AuthenticationResult:
        """Authenticate an active account using an email and password."""
        self._clear_session()
        is_valid, message = validate_email(email)
        if not is_valid:
            self._logger.warning("Login failure: %s", message)
            return AuthenticationResult(False, message)
        if not password:
            self._logger.warning("Login failure: empty password for %s", normalize_email(email))
            return AuthenticationResult(False, "Password cannot be empty.")

        normalized_email = normalize_email(email)
        record = self._database.find_by_email(normalized_email)
        if record is None:
            self._logger.warning("Login failure: email not found for %s", normalized_email)
            return AuthenticationResult(False, "Email not found.")
        if not record.is_active:
            self._logger.warning("Login failure: inactive account for %s", normalized_email)
            return AuthenticationResult(False, "Account is inactive.")
        if not PasswordAuthenticator.verify(record, password):
            self._logger.warning("Invalid password for %s", normalized_email)
            return AuthenticationResult(False, "Invalid password.")

        self._current_record = record
        self.session = Session.from_record(record)
        self._logger.info("Login success for %s", normalized_email)
        return AuthenticationResult(True, "Authentication Successful.")

    def verify_uid(self, uid: str) -> AuthenticationResult:
        """Verify a UID exists and is owned by the authenticated user."""
        if self._current_record is None or self.session is None:
            self._logger.warning("UID verification attempted without an active session")
            return AuthenticationResult(False, "Please authenticate before verifying a UID.")
        normalized_uid = UIDValidator.normalize(uid)
        if not normalized_uid:
            self._logger.warning("UID verification failure: empty UID for %s", self.session.email)
            return AuthenticationResult(False, "Employee UID cannot be empty.")
        record = self._database.find_by_uid(normalized_uid)
        if record is None:
            self._logger.warning("UID verification failure: UID not found: %s", normalized_uid)
            return AuthenticationResult(False, "UID does not exist.")
        if not UIDValidator.belongs_to_user(normalized_uid, self._current_record):
            self._logger.warning("UID ownership failure for %s", self.session.email)
            return AuthenticationResult(False, "UID does not belong to logged-in user.")
        self._logger.info("UID verified for %s", self.session.email)
        return AuthenticationResult(True, "UID verified.")

    def _clear_session(self) -> None:
        self._current_record = None
        self.session = None


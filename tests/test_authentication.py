"""Unit tests for the authentication workflow."""

import unittest

from auth.auth_manager import AuthManager
from database.database import AuthenticationDatabase
from utils.logger import get_logger


class AuthenticationWorkflowTests(unittest.TestCase):
    """Test credential and UID protection requirements."""

    def setUp(self) -> None:
        self.manager = AuthManager(AuthenticationDatabase(), get_logger())

    def test_correct_login(self) -> None:
        self.assertTrue(self.manager.login(" john@company.com ", "JohnPass!2026").success)

    def test_wrong_password(self) -> None:
        result = self.manager.login("john@company.com", "incorrect")
        self.assertFalse(result.success)
        self.assertEqual(result.message, "Invalid password.")

    def test_wrong_email(self) -> None:
        result = self.manager.login("nobody@company.com", "anything")
        self.assertFalse(result.success)
        self.assertEqual(result.message, "Email not found.")

    def test_inactive_account(self) -> None:
        result = self.manager.login("priya@company.com", "PriyaPass!2026")
        self.assertFalse(result.success)
        self.assertEqual(result.message, "Account is inactive.")

    def test_invalid_uid(self) -> None:
        self.manager.login("john@company.com", "JohnPass!2026")
        self.assertEqual(self.manager.verify_uid("EMP9999").message, "UID does not exist.")

    def test_uid_owned_by_another_user(self) -> None:
        self.manager.login("john@company.com", "JohnPass!2026")
        self.assertEqual(
            self.manager.verify_uid("EMP1002").message,
            "UID does not belong to logged-in user.",
        )

    def test_successful_login_and_uid_verification(self) -> None:
        self.assertTrue(self.manager.login("john@company.com", "JohnPass!2026").success)
        self.assertTrue(self.manager.verify_uid("emp1001").success)


if __name__ == "__main__":
    unittest.main()


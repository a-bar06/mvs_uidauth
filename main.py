"""Terminal entry point for the multimodal authentication gateway."""

from __future__ import annotations

import getpass

from auth.auth_manager import AuthManager
from auth.session import Session
from database.database import AuthenticationDatabase
from utils.logger import get_logger


def launch_biometric_verification(session: Session) -> None:
    """Integration point for the face or iris authentication application."""
    print(f"Ready for biometric verification for {session.employee_name}.")
    # Example: launch_face_verification(session)
    # Example: launch_iris_verification(session)


def main() -> None:
    """Run the interactive email, password, and UID authentication flow."""
    logger = get_logger()
    try:
        manager = AuthManager(AuthenticationDatabase(), logger)
    except RuntimeError as error:
        print(f"Authentication service unavailable: {error}")
        return

    print("Multimodal Authentication System")
    print("=" * 32)
    email = input("Email: ")
    password = getpass.getpass("Password: ")
    result = manager.login(email, password)
    if not result.success:
        print(result.message)
        return

    print(result.message)
    uid = input("Enter Employee UID: ")
    uid_result = manager.verify_uid(uid)
    print(uid_result.message)
    if uid_result.success and manager.session.authenticated:
        launch_biometric_verification(manager.session)


if __name__ == "__main__":
    main()


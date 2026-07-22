# Multimodal Authentication Gateway

A terminal-based, pure-Python authentication module that validates email/password credentials before handing an employee to face, iris, or other biometric verification.

## Run

Requires Python 3.10 or later and no external packages.

```bash
python main.py
python -m unittest discover -s tests -v
```

Sample credentials: `john@company.com` / `JohnPass!2026`, then UID `EMP1001`.

## Architecture

```
main.py                 terminal flow and biometric integration hook
auth/                   login orchestration, password, UID, session services
database/               JSON repository and typed authentication record model
utils/                  email validation, PBKDF2 hashing, audit logging
tests/                  end-to-end workflow unit tests
```

`AuthManager` is the public orchestration service. It first validates and normalizes the email, looks up the account, blocks inactive accounts, and verifies the password. It then creates a `Session` containing UID, email, employee name, department, role, UTC login time, and an authenticated flag. UID verification confirms both that the UID exists and that it belongs to this session's logged-in account.

## Password security

Passwords are never stored or logged as plaintext. The JSON database stores salted `hashlib.pbkdf2_hmac` SHA-256 hashes with 310,000 iterations. Comparison uses `hmac.compare_digest`. To add a user, generate their hash in a Python shell:

```python
from utils.hashing import hash_password
print(hash_password("A-strong-password"))
```

Add an object with `uid`, normalized `email`, generated `password_hash`, `name`, `department`, `role`, and `status` (`Active` or `Inactive`) to `database/auth_records.json`. Keep UIDs and emails unique.

## Reliability and logging

The application handles blank/invalid emails, blank passwords, missing users, incorrect passwords, inactive accounts, missing or malformed UIDs, missing JSON databases, corrupted JSON, and malformed records without a traceback in the terminal. Audit events are written to `logs/authentication.log`; passwords are never included.

## Biometric integration

After successful UID validation, `main.py` calls `launch_biometric_verification(session)`. Replace its commented examples with your downstream integration, e.g. `launch_face_verification(session)` or `launch_iris_verification(session)`. The `Session` is the safe context to pass downstream.

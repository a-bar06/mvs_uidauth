"""Application configuration."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database" / "auth_records.json"
LOG_PATH = BASE_DIR / "logs" / "authentication.log"
PBKDF2_ITERATIONS = 310_000


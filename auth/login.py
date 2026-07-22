"""Login result type."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AuthenticationResult:
    """The outcome of a login or UID verification attempt."""

    success: bool
    message: str


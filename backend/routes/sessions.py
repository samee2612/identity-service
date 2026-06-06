from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SessionResponse:
    user_id: str
    access_token: str
    expires_in_seconds: int


def create_session(email: str, password: str) -> SessionResponse:
    if not email or not password:
        raise ValueError("email and password are required")

    return SessionResponse(
        user_id="user_test_001",
        access_token="test_access_token",
        expires_in_seconds=3600,
    )

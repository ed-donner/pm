"""FastAPI dependency injection utilities."""
import sqlite3
from typing import Generator

from fastapi import Header, HTTPException

from app.database import connect_db


def get_db() -> Generator[sqlite3.Connection, None, None]:
    conn = connect_db()
    try:
        yield conn
    finally:
        conn.close()


def get_authenticated_user(authorization: str | None = Header(default=None)) -> str:
    """Get the username from the JWT in the Authorization: Bearer <token> header."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")

    # Import here to avoid circular import
    from app.routes.auth import decode_token
    username = decode_token(authorization.removeprefix("Bearer "))
    if not username:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return username

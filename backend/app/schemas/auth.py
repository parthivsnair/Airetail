"""
Authentication schemas.
"""
from pydantic import BaseModel
from typing import Optional


class LoginRequest(BaseModel):
    """Login request schema."""
    role: str  # "admin" or "customer"


class LoginResponse(BaseModel):
    """Login response schema."""
    id: int
    name: str
    role: str
    email: Optional[str] = None
    message: str = "Login successful"

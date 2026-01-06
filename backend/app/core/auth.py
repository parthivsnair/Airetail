"""
Authentication and authorization utilities.
Simple role-based auth for demo purposes.
"""
from typing import Optional
from pydantic import BaseModel


class AuthUser(BaseModel):
    """Authenticated user model."""
    id: int
    name: str
    role: str  # "admin" or "customer"
    email: Optional[str] = None


class LoginRequest(BaseModel):
    """Login request model."""
    role: str  # "admin" or "customer"
    user_id: Optional[int] = None


# Mock users for demo
MOCK_USERS = {
    "admin": AuthUser(id=1, name="Admin User", role="admin", email="admin@litmus7.com"),
    "customer": AuthUser(id=2, name="Customer User", role="customer", email="customer@example.com")
}


def authenticate_user(role: str, user_id: Optional[int] = None) -> Optional[AuthUser]:
    """
    Simple authentication for demo.
    Returns mock user based on role.
    """
    return MOCK_USERS.get(role)

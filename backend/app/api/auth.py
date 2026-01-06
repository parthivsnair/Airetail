"""
API routes for authentication.
"""
from fastapi import APIRouter, HTTPException, status
from app.schemas.auth import LoginRequest, LoginResponse
from app.core.auth import authenticate_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    Simple login endpoint - returns mock user based on role.
    In production, this would validate credentials and return a JWT token.
    """
    user = authenticate_user(request.role)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    return LoginResponse(
        id=user.id,
        name=user.name,
        role=user.role,
        email=user.email,
        message=f"Logged in as {user.role}"
    )

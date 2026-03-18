from fastapi import APIRouter, status, Request
from app.schemas import TokenResponse, UserLogin
from app.services.auth_service import auth_service

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
async def login(request: Request, body: UserLogin):
    """Login and receive a JWT token."""
    return await auth_service.login_data(request, body)
from fastapi import APIRouter, status, Request
from app.schemas import TokenResponse, UserCreate
from app.services import user_service

router = APIRouter(prefix="/user", tags=["Users"])

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(request: Request, body: UserCreate):
    """Register a new user and return a JWT token."""
    return await user_service.user_data(request, body)
from fastapi import APIRouter
from app.api import (
    healtth,
    auth,
    user,
    analytics
)

api_router = APIRouter(prefix="/api")
api_router.include_router(healtth.router)
api_router.include_router(auth.router)
api_router.include_router(user.router)
api_router.include_router(analytics.router)
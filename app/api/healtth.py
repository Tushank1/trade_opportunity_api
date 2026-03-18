from fastapi import APIRouter, status
from datetime import datetime

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("", status_code=status.HTTP_200_OK)
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}
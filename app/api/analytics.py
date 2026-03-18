from fastapi import APIRouter, Depends
from typing import Annotated
from app.schemas import AnalysisResponse, SectorRequest
from app.middleware.rate_limit import check_rate_limit
from app.core.logger import logger
from app.storage.memory_store import sessions_db
from datetime import datetime
import uuid
from app.core.security import get_current_user
from app.services import fetch_market_news, generate_report

router = APIRouter(prefix="/analyze", tags=["Analysis"])

@router.get("/{sector}", response_model=AnalysisResponse)
async def analyze_sector(
    sector: str,
    current_user: Annotated[dict, Depends(get_current_user)],
):
    """
    Analyze an Indian market sector and return a structured markdown report.

    - **sector**: e.g. `pharmaceuticals`, `technology`, `agriculture`
    - Requires Bearer token from `/auth/login` or `/auth/register`
    """
    # Validate via Pydantic
    validated = SectorRequest(sector=sector)

    # Rate limit per user
    check_rate_limit(f"analyze:{current_user['username']}")

    # Track session
    session_id = str(uuid.uuid4())
    sessions_db[session_id] = {
        "username": current_user["username"],
        "sector": validated.sector,
        "created_at": datetime.utcnow().isoformat(),
    }
    logger.info(
        "Analysis request | user=%s | sector=%s | session=%s",
        current_user["username"],
        validated.sector,
        session_id,
    )

    news = await fetch_market_news(validated.sector)
    report = await generate_report(validated.sector, news)

    return AnalysisResponse(
        sector=validated.sector,
        generated_at=datetime.utcnow().isoformat(),
        report=report,
        session_id=session_id,
    )
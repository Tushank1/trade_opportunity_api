from pydantic import BaseModel, Field, field_validator
import re

class SectorRequest(BaseModel):
    sector: str = Field(..., min_length=2, max_length=100)

    @field_validator("sector")
    @classmethod
    def sector_safe(cls, v: str) -> str:
        if not re.match(r"^[a-zA-Z0-9\s\-&]+$", v):
            raise ValueError("Sector name contains invalid characters")
        return v.strip().lower()


class AnalysisResponse(BaseModel):
    sector: str
    generated_at: str
    report: str
    session_id: str
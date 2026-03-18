from fastapi import HTTPException, status
from app.config.settings import settings
from app.core.logger import logger
import httpx

async def generate_report(sector: str, news_context: str) -> str:
    prompt = f"""
You are a senior financial market analyst specializing in Indian markets.

Recent news headlines for the "{sector}" sector in India:
{news_context}

Analyze the "{sector}" sector in India using the above news and your knowledge of recent trends.

Generate a detailed, structured markdown report with the following sections:

## 📰 Recent Market Trends
- Key developments in last 6-12 months
- Government policies or global impact

## 📈 Growth Opportunities
- High potential segments
- Emerging business models

## ⚠️ Risks & Challenges
- Regulatory risks
- Market competition
- Economic factors

## 💡 Trade Opportunities
- Short-term opportunities
- Long-term investment ideas
- Type of companies to focus on (large-cap, mid-cap, etc.)

## 🧠 Final Insight
- Clear 2-3 line expert summary

IMPORTANT:
- Be specific to India
- Avoid generic statements
- Keep it practical for investors
"""
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models"
        f"/{settings.gemini_model}:generateContent?key={settings.gemini_api_key}"
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 8192},
    }
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, json=payload)
        if resp.status_code != 200:
            logger.error("Gemini API error %s: %s", resp.status_code, resp.text)
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Gemini API returned {resp.status_code}",
            )
        data = resp.json()

    try:
        report = data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError) as exc:
        logger.error("Unexpected Gemini response structure: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Unexpected response from Gemini API",
        )

    logger.info("Report generated for sector: %s", sector)
    return report
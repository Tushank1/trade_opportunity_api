import httpx, re
from app.core.logger import logger

async def fetch_market_news(sector: str) -> str:
    """Fetch recent news headlines for the sector from Google News RSS."""
    url = (
        f"https://news.google.com/rss/search"
        f"?q={sector.replace(' ', '+')}+india+market"
        f"&hl=en-IN&gl=IN&ceid=IN:en"
    )
    headers = {"User-Agent": "Mozilla/5.0 (compatible; TradeAPIBot/1.0)"}
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(url, headers=headers, follow_redirects=True)
            resp.raise_for_status()
            text = resp.text
            # Extract <title> tags (skip first — it's the feed title)
            titles = re.findall(r"<title><!\[CDATA\[(.*?)\]\]></title>", text)
            if not titles:
                titles = re.findall(r"<title>(.*?)</title>", text)
            headlines = titles[1:11]  # up to 10 news headlines
            if headlines:
                logger.info("Fetched %d headlines for sector: %s", len(headlines), sector)
                return "\n".join(f"- {h}" for h in headlines)
    except Exception as exc:
        logger.warning("News fetch failed for %s: %s", sector, exc)
    return "No recent news data available."
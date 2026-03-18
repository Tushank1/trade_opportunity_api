from fastapi import HTTPException, status
import time
from app.core.logger import logger
from app.config.settings import settings
from app.storage.memory_store import rate_limit_store

def check_rate_limit(key: str) -> None:
    now = time.time()
    window_start = now - settings.rate_limit_window_seconds
    timestamps = rate_limit_store[key]
    # Purge old entries
    rate_limit_store[key] = [t for t in timestamps if t > window_start]
    if len(rate_limit_store[key]) >= settings.rate_limit_requests:
        logger.warning("Rate limit exceeded for key: %s", key)
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Rate limit exceeded. Max {settings.rate_limit_requests} requests per {settings.rate_limit_window_seconds}s window.",
        )
    rate_limit_store[key].append(now)
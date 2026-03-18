from fastapi import FastAPI
from app.config.settings import settings
from app.api import api_router
from app.middleware.cors import setup_cors_middleware
from app.core.logger import logger

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Trade Opportunities API",
    debug=settings.debug,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

# Include API routers
app.include_router(api_router)

setup_cors_middleware(app)

@app.on_event("startup")
async def startup():
    logger.info("Application started")

@app.on_event("shutdown")
async def shutdown():
    logger.info("Application shutdown")

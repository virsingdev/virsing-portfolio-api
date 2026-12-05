from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from app.api.v1.endpoints.contact import limiter
from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.database import engine

settings = get_settings()

# Upload directory
upload_path = Path(settings.UPLOAD_DIR)
upload_path.mkdir(parents=True, exist_ok=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle management.

    Database schema changes must be handled through Alembic.
    """
    upload_path.mkdir(parents=True, exist_ok=True)

    yield

    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="REST API and CMS backend for Virsing Vasava's portfolio.",
    lifespan=lifespan,
    docs_url="/api/docs" if settings.DEBUG else None,
    redoc_url="/api/redoc" if settings.DEBUG else None,
    openapi_url="/api/openapi.json" if settings.DEBUG else None,
)

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
)

app.add_middleware(SlowAPIMiddleware)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static media files
app.mount(
    "/uploads",
    StaticFiles(directory=str(upload_path)),
    name="uploads",
)

# API routes
app.include_router(api_router, prefix="/api")


@app.get(
    "/api/health",
    tags=["Health"],
    summary="Application health check",
)
async def health_check():
    return {
        "status": "ok",
        "app": settings.APP_NAME,
    }


@app.get(
    "/api/health/ready",
    tags=["Health"],
    summary="Application readiness check",
)
async def readiness_check():
    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "app": settings.APP_NAME,
            "database": "connected",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "status": "not_ready",
                "database": "unavailable",
            },
        )

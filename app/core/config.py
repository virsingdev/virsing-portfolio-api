from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    APP_NAME: str = "Virsing Portfolio API"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "706f05558d2026cebf09734a173ab07403594fa230e9a2e0fde9928b59679e47"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"

    DATABASE_URL: str = "sqlite+aiosqlite:///./virsing.db"

    ADMIN_EMAIL: str = "admin@virsing.com"
    ADMIN_PASSWORD: str = "Admin@123#$%"

    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "https://virsing.com",
        "https://www.virsing.com",
    ]

    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE_MB: int = 10
    CONTACT_RATE_LIMIT: str = "5/minute"


@lru_cache
def get_settings() -> Settings:
    return Settings()

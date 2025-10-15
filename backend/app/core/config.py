from __future__ import annotations

from functools import lru_cache
from typing import Optional

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    APP_NAME: str = "SkillSprint"
    DEBUG: bool = True

    # Security / Auth
    SECRET_KEY: str = "change-this-in-prod"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24
    ALGORITHM: str = "HS256"

    # Database
    # Default to local SQLite for quick start. Override with PostgreSQL via .env
    # Example: postgresql+psycopg2://postgres:postgres@localhost:5432/skillsprint
    DATABASE_URL: str = "sqlite:///./skillsprint.db"

    # CORS
    BACKEND_CORS_ORIGINS: list[str] = ["*"]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


class HealthConfig(BaseModel):
    database_url: str
    debug: bool


def get_health_config() -> HealthConfig:
    s = get_settings()
    return HealthConfig(database_url=s.DATABASE_URL, debug=s.DEBUG)

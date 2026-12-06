"""Validated application settings loaded from environment variables and ``.env``."""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Application settings shared by backend modules."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_ignore_empty=False,
        extra="ignore",
        populate_by_name=True,
    )

    app_name: str = "Cognitive Workspace API"
    api_description: str = (
        "API for organizing information, managing tasks, and providing "
        "intelligent assistance."
    )
    app_env: Literal["development", "testing", "staging", "production"] = "development"
    debug: bool = False
    api_version: str = "0.1.0"
    api_prefix: str = "/api/v1"
    host: str = "0.0.0.0"
    port: int = Field(default=8000, ge=1, le=65535)

    database_url: SecretStr = Field(
        validation_alias="DATABASE_URL",
        repr=False,
    )
    secret_key: SecretStr = Field(
        validation_alias="SECRET_KEY",
        repr=False,
    )

    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = Field(default=30, gt=0)
    jwt_refresh_token_expire_days: int = Field(default=7, gt=0)

    llm_provider: str | None = None
    openai_api_key: SecretStr | None = Field(default=None, repr=False)
    groq_api_key: SecretStr | None = Field(default=None, repr=False)
    embedding_model: str | None = None
    vector_database: str | None = None

    redis_url: SecretStr | None = Field(default=None, repr=False)
    frontend_url: str = "http://localhost:5173"
    backend_url: str = "http://localhost:8000"

    @field_validator("database_url")
    @classmethod
    def database_url_must_not_be_blank(cls, value: SecretStr) -> SecretStr:
        """Reject an empty database URL with a useful configuration hint."""
        if not value.get_secret_value().strip():
            raise ValueError("Set DATABASE_URL to a non-empty database connection URL.")
        return value

    @field_validator("secret_key")
    @classmethod
    def secret_key_must_not_be_blank(cls, value: SecretStr) -> SecretStr:
        """Reject an empty secret instead of starting with a weak default."""
        if not value.get_secret_value().strip():
            raise ValueError("Set SECRET_KEY to a non-empty application secret.")
        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Create settings once and reuse them throughout the application."""
    return Settings()


settings = get_settings()

__all__ = ["Settings", "get_settings", "settings"]

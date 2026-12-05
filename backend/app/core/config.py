"""Settings shared by the Cognitive Workspace backend."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application metadata loaded from the environment when available."""

    app_name: str = "Cognitive Workspace API"
    api_description: str = (
        "API for organizing information, managing tasks, and providing "
        "intelligent assistance."
    )
    api_version: str = "0.1.0"

    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

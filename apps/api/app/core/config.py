from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Ecom Visual Studio API"
    app_version: str = "0.1.0"
    environment: str = Field(default="development", alias="ENVIRONMENT")
    database_url: str = Field(
        default="postgresql+psycopg://postgres:postgres@localhost:5432/ecom_visual_studio",
        alias="DATABASE_URL",
    )
    execution_mode: str = Field(default="thread", alias="EXECUTION_MODE")
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    queue_name: str = Field(default="ecom_tasks", alias="QUEUE_NAME")
    enable_real_model_calls: bool = Field(default=False, alias="ENABLE_REAL_MODEL_CALLS")
    model_timeout_seconds: int = Field(default=60, alias="MODEL_TIMEOUT_SECONDS")
    local_storage_root: str = Field(default="storage", alias="LOCAL_STORAGE_ROOT")

    text_provider: str = Field(default="openai", alias="TEXT_PROVIDER")
    text_model: str = Field(default="gpt-4.1", alias="TEXT_MODEL")
    image_provider: str = Field(default="openai", alias="IMAGE_PROVIDER")
    image_model: str = Field(default="gpt-image-1", alias="IMAGE_MODEL")
    video_provider: str = Field(default="gemini", alias="VIDEO_PROVIDER")
    video_model: str = Field(default="veo", alias="VIDEO_MODEL")

    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    openai_base_url: str = Field(default="https://api.openai.com/v1", alias="OPENAI_BASE_URL")
    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    anthropic_base_url: str = Field(default="https://api.anthropic.com", alias="ANTHROPIC_BASE_URL")
    gemini_api_key: str | None = Field(default=None, alias="GEMINI_API_KEY")
    gemini_base_url: str = Field(default="https://generativelanguage.googleapis.com/v1beta", alias="GEMINI_BASE_URL")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

    @property
    def local_storage_path(self) -> Path:
        return Path(self.local_storage_root).resolve()


settings = Settings()

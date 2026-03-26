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

    text_provider: str = Field(default="openai", alias="TEXT_PROVIDER")
    text_model: str = Field(default="gpt-4.1", alias="TEXT_MODEL")
    image_provider: str = Field(default="openai", alias="IMAGE_PROVIDER")
    image_model: str = Field(default="gpt-image-1", alias="IMAGE_MODEL")
    video_provider: str = Field(default="gemini", alias="VIDEO_PROVIDER")
    video_model: str = Field(default="veo", alias="VIDEO_MODEL")

    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    gemini_api_key: str | None = Field(default=None, alias="GEMINI_API_KEY")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )


settings = Settings()

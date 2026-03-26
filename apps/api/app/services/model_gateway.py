from abc import ABC, abstractmethod

from app.core.config import settings
from app.schemas.models import ModelConfigView


class BaseModelProvider(ABC):
    kind: str

    @abstractmethod
    async def generate(self, payload: dict) -> dict:
        raise NotImplementedError


class OpenAIProvider(BaseModelProvider):
    kind = "openai"

    async def generate(self, payload: dict) -> dict:
        return {"provider": self.kind, "payload": payload}


class AnthropicProvider(BaseModelProvider):
    kind = "anthropic"

    async def generate(self, payload: dict) -> dict:
        return {"provider": self.kind, "payload": payload}


class GeminiProvider(BaseModelProvider):
    kind = "gemini"

    async def generate(self, payload: dict) -> dict:
        return {"provider": self.kind, "payload": payload}


def list_model_configs() -> list[ModelConfigView]:
    return [
        ModelConfigView(kind="text", provider=settings.text_provider, model=settings.text_model),
        ModelConfigView(kind="image", provider=settings.image_provider, model=settings.image_model),
        ModelConfigView(kind="video", provider=settings.video_provider, model=settings.video_model),
    ]


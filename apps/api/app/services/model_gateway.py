import json
from abc import ABC, abstractmethod

import httpx

from app.core.config import settings
from app.schemas.models import ModelConfigListResponse, ModelConfigView, TextGenerationRequest, TextGenerationResult


class BaseModelProvider(ABC):
    kind: str
    model: str

    @abstractmethod
    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        raise NotImplementedError


class OpenAIProvider(BaseModelProvider):
    kind = "openai"

    def __init__(self) -> None:
        self.model = settings.text_model

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.openai_api_key:
            return self._fallback(request)

        response = httpx.post(
            f"{settings.openai_base_url}/chat/completions",
            headers={"Authorization": f"Bearer {settings.openai_api_key}"},
            json={
                "model": self.model,
                "temperature": request.temperature,
                "max_tokens": request.max_tokens,
                "messages": [
                    {"role": "system", "content": request.system_prompt},
                    {"role": "user", "content": request.user_prompt},
                ],
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["choices"][0]["message"]["content"]
        return TextGenerationResult(provider=self.kind, model=self.model, content=content, raw_response=payload)

    def _fallback(self, request: TextGenerationRequest) -> TextGenerationResult:
        return TextGenerationResult(
            provider=self.kind,
            model=self.model,
            content=self._mock_json(request),
            used_fallback=True,
        )

    def _mock_json(self, request: TextGenerationRequest) -> str:
        subject = request.metadata.get("subject", "商品")
        category = request.metadata.get("category", "通用类目")
        platform = request.metadata.get("platform", "amazon")
        language = request.metadata.get("language", "zh-CN")
        return json.dumps(
            {
                "title": f"{platform} {subject} | {category}",
                "bullets": [
                    f"适配 {language} 市场表达",
                    "突出核心卖点",
                    "适合电商上架页展示",
                ],
                "description": f"围绕 {subject} 的材质、场景、受众和购买理由组织长描述。",
            },
            ensure_ascii=False,
        )


class AnthropicProvider(OpenAIProvider):
    kind = "anthropic"

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.anthropic_api_key:
            return self._fallback(request)

        response = httpx.post(
            f"{settings.anthropic_base_url}/v1/messages",
            headers={
                "x-api-key": settings.anthropic_api_key,
                "anthropic-version": "2023-06-01",
            },
            json={
                "model": self.model,
                "max_tokens": request.max_tokens,
                "system": request.system_prompt,
                "messages": [{"role": "user", "content": request.user_prompt}],
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["content"][0]["text"]
        return TextGenerationResult(provider=self.kind, model=self.model, content=content, raw_response=payload)


class GeminiProvider(OpenAIProvider):
    kind = "gemini"

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.gemini_api_key:
            return self._fallback(request)

        response = httpx.post(
            f"{settings.gemini_base_url}/models/{self.model}:generateContent",
            params={"key": settings.gemini_api_key},
            json={
                "contents": [{"parts": [{"text": f"{request.system_prompt}\n\n{request.user_prompt}"}]}],
                "generationConfig": {
                    "temperature": request.temperature,
                    "maxOutputTokens": request.max_tokens,
                },
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["candidates"][0]["content"]["parts"][0]["text"]
        return TextGenerationResult(provider=self.kind, model=self.model, content=content, raw_response=payload)


class ModelGateway:
    def __init__(self) -> None:
        self.providers = {
            "openai": OpenAIProvider(),
            "anthropic": AnthropicProvider(),
            "gemini": GeminiProvider(),
        }

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        provider = self.providers.get(settings.text_provider.lower())
        if provider is None:
            raise ValueError(f"Unsupported text provider: {settings.text_provider}")
        return provider.generate_text(request)


model_gateway = ModelGateway()


def list_model_configs() -> list[ModelConfigView]:
    return [
        ModelConfigView(kind="text", provider=settings.text_provider, model=settings.text_model),
        ModelConfigView(kind="image", provider=settings.image_provider, model=settings.image_model),
        ModelConfigView(kind="video", provider=settings.video_provider, model=settings.video_model),
    ]

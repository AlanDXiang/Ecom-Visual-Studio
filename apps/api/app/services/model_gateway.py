import json
from abc import ABC, abstractmethod

import httpx

from app.core.config import settings
from app.schemas.models import (
    ImageAssetResult,
    ImageGenerationRequest,
    ImageGenerationResult,
    ImageProcessingRequest,
    ImageProcessingResult,
    ModelConfigView,
    TextGenerationRequest,
    TextGenerationResult,
    VideoGenerationRequest,
    VideoGenerationResult,
)


class BaseModelProvider(ABC):
    kind: str
    text_model: str
    image_model: str
    video_model: str

    @abstractmethod
    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        raise NotImplementedError

    @abstractmethod
    def generate_images(self, request: ImageGenerationRequest) -> ImageGenerationResult:
        raise NotImplementedError

    @abstractmethod
    def process_image(self, request: ImageProcessingRequest) -> ImageProcessingResult:
        raise NotImplementedError

    @abstractmethod
    def generate_video(self, request: VideoGenerationRequest) -> VideoGenerationResult:
        raise NotImplementedError


class OpenAIProvider(BaseModelProvider):
    kind = "openai"

    def __init__(self) -> None:
        self.text_model = settings.text_model
        self.image_model = settings.image_model
        self.video_model = settings.video_model

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.openai_api_key:
            return self._fallback_text(request)
        response = httpx.post(
            f"{settings.openai_base_url}/chat/completions",
            headers={"Authorization": f"Bearer {settings.openai_api_key}"},
            json={
                "model": self.text_model,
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
        return TextGenerationResult(provider=self.kind, model=self.text_model, content=content, raw_response=payload)

    def generate_images(self, request: ImageGenerationRequest) -> ImageGenerationResult:
        if not settings.enable_real_model_calls or not settings.openai_api_key:
            return self._fallback_images(request)
        response = httpx.post(
            f"{settings.openai_base_url}/images/generations",
            headers={"Authorization": f"Bearer {settings.openai_api_key}"},
            json={
                "model": self.image_model,
                "prompt": request.prompt,
                "size": request.size,
                "n": request.count,
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        images = [
            ImageAssetResult(label=f"scene_{index + 1}", url=item.get("url", ""), metadata={"revised_prompt": item.get("revised_prompt")})
            for index, item in enumerate(payload.get("data", []))
        ]
        return ImageGenerationResult(provider=self.kind, model=self.image_model, images=images, raw_response=payload)

    def process_image(self, request: ImageProcessingRequest) -> ImageProcessingResult:
        return self._fallback_process(request)

    def generate_video(self, request: VideoGenerationRequest) -> VideoGenerationResult:
        return self._fallback_video(request)

    def _fallback_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        return TextGenerationResult(provider=self.kind, model=self.text_model, content=self._mock_text_json(request), used_fallback=True)

    def _fallback_images(self, request: ImageGenerationRequest) -> ImageGenerationResult:
        category = request.metadata.get("category", "general")
        images = [
            ImageAssetResult(label=f"image_{index + 1}", url=f"/placeholder/{category}/generated-{index + 1}.png", metadata={"prompt": request.prompt, "size": request.size})
            for index in range(request.count)
        ]
        return ImageGenerationResult(provider=self.kind, model=self.image_model, images=images, used_fallback=True)

    def _fallback_process(self, request: ImageProcessingRequest) -> ImageProcessingResult:
        category = request.metadata.get("category", "general")
        return ImageProcessingResult(provider=self.kind, model=self.image_model, output_url=f"/placeholder/{category}/{request.operation}.png", used_fallback=True, raw_response={"operation": request.operation, "asset_id": request.asset_id})

    def _fallback_video(self, request: VideoGenerationRequest) -> VideoGenerationResult:
        category = request.metadata.get("category", "general")
        return VideoGenerationResult(
            provider=self.kind,
            model=self.video_model,
            video_url=f"/placeholder/{category}/showcase-video.mp4",
            cover_url=f"/placeholder/{category}/showcase-cover.png",
            used_fallback=True,
            raw_response={"duration_seconds": request.duration_seconds, "ratio": request.ratio},
        )

    def _mock_text_json(self, request: TextGenerationRequest) -> str:
        subject = request.metadata.get("subject", "商品")
        category = request.metadata.get("category", "通用类目")
        platform = request.metadata.get("platform", "amazon")
        language = request.metadata.get("language", "zh-CN")
        return json.dumps(
            {
                "title": f"{platform} {subject} | {category}",
                "bullets": [f"适配 {language} 市场表达", "突出核心卖点", "适合电商上架页展示"],
                "description": f"围绕 {subject} 的材质、场景、受众和购买理由组织长描述。",
            },
            ensure_ascii=False,
        )


class AnthropicProvider(OpenAIProvider):
    kind = "anthropic"

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.anthropic_api_key:
            return self._fallback_text(request)
        response = httpx.post(
            f"{settings.anthropic_base_url}/v1/messages",
            headers={"x-api-key": settings.anthropic_api_key, "anthropic-version": "2023-06-01"},
            json={
                "model": self.text_model,
                "max_tokens": request.max_tokens,
                "system": request.system_prompt,
                "messages": [{"role": "user", "content": request.user_prompt}],
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["content"][0]["text"]
        return TextGenerationResult(provider=self.kind, model=self.text_model, content=content, raw_response=payload)


class GeminiProvider(OpenAIProvider):
    kind = "gemini"

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        if not settings.enable_real_model_calls or not settings.gemini_api_key:
            return self._fallback_text(request)
        response = httpx.post(
            f"{settings.gemini_base_url}/models/{self.text_model}:generateContent",
            params={"key": settings.gemini_api_key},
            json={
                "contents": [{"parts": [{"text": f"{request.system_prompt}\n\n{request.user_prompt}"}]}],
                "generationConfig": {"temperature": request.temperature, "maxOutputTokens": request.max_tokens},
            },
            timeout=settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["candidates"][0]["content"]["parts"][0]["text"]
        return TextGenerationResult(provider=self.kind, model=self.text_model, content=content, raw_response=payload)


class ModelGateway:
    def __init__(self) -> None:
        self.providers = {"openai": OpenAIProvider(), "anthropic": AnthropicProvider(), "gemini": GeminiProvider()}

    def generate_text(self, request: TextGenerationRequest) -> TextGenerationResult:
        provider = self.providers.get(settings.text_provider.lower())
        if provider is None:
            raise ValueError(f"Unsupported text provider: {settings.text_provider}")
        return provider.generate_text(request)

    def generate_images(self, request: ImageGenerationRequest) -> ImageGenerationResult:
        provider = self.providers.get(settings.image_provider.lower())
        if provider is None:
            raise ValueError(f"Unsupported image provider: {settings.image_provider}")
        return provider.generate_images(request)

    def process_image(self, request: ImageProcessingRequest) -> ImageProcessingResult:
        provider = self.providers.get(settings.image_provider.lower())
        if provider is None:
            raise ValueError(f"Unsupported image provider: {settings.image_provider}")
        return provider.process_image(request)

    def generate_video(self, request: VideoGenerationRequest) -> VideoGenerationResult:
        provider = self.providers.get(settings.video_provider.lower())
        if provider is None:
            raise ValueError(f"Unsupported video provider: {settings.video_provider}")
        return provider.generate_video(request)


model_gateway = ModelGateway()


def list_model_configs() -> list[ModelConfigView]:
    return [
        ModelConfigView(kind="text", provider=settings.text_provider, model=settings.text_model),
        ModelConfigView(kind="image", provider=settings.image_provider, model=settings.image_model),
        ModelConfigView(kind="video", provider=settings.video_provider, model=settings.video_model),
    ]

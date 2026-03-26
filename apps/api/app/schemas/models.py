from pydantic import BaseModel, Field


class ModelConfigView(BaseModel):
    kind: str
    provider: str
    model: str


class ModelConfigListResponse(BaseModel):
    items: list[ModelConfigView]


class TextGenerationRequest(BaseModel):
    system_prompt: str
    user_prompt: str
    temperature: float = 0.4
    max_tokens: int = 1200
    metadata: dict = Field(default_factory=dict)


class TextGenerationResult(BaseModel):
    provider: str
    model: str
    content: str
    used_fallback: bool = False
    raw_response: dict = Field(default_factory=dict)


class ImageGenerationRequest(BaseModel):
    prompt: str
    size: str = "1024x1024"
    count: int = 1
    reference_asset_ids: list[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)


class ImageAssetResult(BaseModel):
    label: str
    url: str
    metadata: dict = Field(default_factory=dict)


class ImageGenerationResult(BaseModel):
    provider: str
    model: str
    images: list[ImageAssetResult]
    used_fallback: bool = False
    raw_response: dict = Field(default_factory=dict)


class ImageProcessingRequest(BaseModel):
    asset_id: str | None = None
    source_url: str | None = None
    operation: str
    metadata: dict = Field(default_factory=dict)


class ImageProcessingResult(BaseModel):
    provider: str
    model: str
    output_url: str
    used_fallback: bool = False
    raw_response: dict = Field(default_factory=dict)


class VideoGenerationRequest(BaseModel):
    prompt: str
    duration_seconds: int = 5
    ratio: str = "1:1"
    reference_asset_ids: list[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)


class VideoGenerationResult(BaseModel):
    provider: str
    model: str
    video_url: str
    cover_url: str | None = None
    used_fallback: bool = False
    raw_response: dict = Field(default_factory=dict)

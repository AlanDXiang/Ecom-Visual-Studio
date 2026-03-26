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

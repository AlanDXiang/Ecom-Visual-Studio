from pydantic import BaseModel


class ModelConfigView(BaseModel):
    kind: str
    provider: str
    model: str


class ModelConfigListResponse(BaseModel):
    items: list[ModelConfigView]


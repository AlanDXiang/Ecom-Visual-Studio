from pydantic import BaseModel


class TemplateRecord(BaseModel):
    id: str
    template_type: str
    category: str | None = None
    title: str
    summary: str
    content: dict
    enabled: bool = True


class TemplateCreateRequest(BaseModel):
    template_type: str
    category: str | None = None
    title: str
    summary: str
    content: dict
    enabled: bool = True


class TemplateUpdateRequest(BaseModel):
    template_type: str | None = None
    category: str | None = None
    title: str | None = None
    summary: str | None = None
    content: dict | None = None
    enabled: bool | None = None


class TemplateResponse(BaseModel):
    template: TemplateRecord


class TemplateListResponse(BaseModel):
    items: list[TemplateRecord]

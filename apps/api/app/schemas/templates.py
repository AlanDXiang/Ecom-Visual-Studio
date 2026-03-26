from pydantic import BaseModel


class TemplateRecord(BaseModel):
    id: str
    template_type: str
    category: str
    title: str
    summary: str
    content: dict


class TemplateListResponse(BaseModel):
    items: list[TemplateRecord]

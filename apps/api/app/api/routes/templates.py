from fastapi import APIRouter, Query

from app.schemas.templates import TemplateListResponse
from app.services.template_service import template_service

router = APIRouter()


@router.get('', response_model=TemplateListResponse)
async def list_templates(category: str | None = Query(default=None)) -> TemplateListResponse:
    return TemplateListResponse(items=template_service.list_templates(category))

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.templates import (
    TemplateCreateRequest,
    TemplateListResponse,
    TemplateResponse,
    TemplateUpdateRequest,
)
from app.services.template_service import template_service

router = APIRouter()


@router.get("", response_model=TemplateListResponse)
async def list_templates(
    category: str | None = Query(default=None),
    template_type: str | None = Query(default=None),
    enabled: bool | None = Query(default=True),
    db: Session = Depends(get_db),
) -> TemplateListResponse:
    return TemplateListResponse(
        items=template_service.list_templates(
            db,
            category=category,
            template_type=template_type,
            enabled=enabled,
        )
    )


@router.get("/{template_id}", response_model=TemplateResponse)
async def get_template(template_id: str, db: Session = Depends(get_db)) -> TemplateResponse:
    template = template_service.get_template(db, template_id)
    if template is None:
        raise HTTPException(status_code=404, detail="Template not found")
    return TemplateResponse(template=template)


@router.post("", response_model=TemplateResponse, status_code=201)
async def create_template(payload: TemplateCreateRequest, db: Session = Depends(get_db)) -> TemplateResponse:
    return TemplateResponse(template=template_service.create_template(db, payload))


@router.put("/{template_id}", response_model=TemplateResponse)
async def update_template(
    template_id: str,
    payload: TemplateUpdateRequest,
    db: Session = Depends(get_db),
) -> TemplateResponse:
    template = template_service.update_template(db, template_id, payload)
    if template is None:
        raise HTTPException(status_code=404, detail="Template not found")
    return TemplateResponse(template=template)


@router.delete("/{template_id}", status_code=204)
async def delete_template(template_id: str, db: Session = Depends(get_db)) -> Response:
    deleted = template_service.delete_template(db, template_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Template not found")
    return Response(status_code=204)

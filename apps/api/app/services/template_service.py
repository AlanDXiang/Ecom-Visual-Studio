from sqlalchemy.orm import Session

from app.db.models import Template
from app.repositories.template_repository import template_repository
from app.schemas.templates import TemplateCreateRequest, TemplateRecord, TemplateUpdateRequest
from app.services.template_seed import DEFAULT_TEMPLATES


class TemplateService:
    def ensure_seeded(self, db: Session) -> None:
        for payload in DEFAULT_TEMPLATES:
            if template_repository.get_template(db, payload["id"]) is not None:
                continue
            template_repository.create_template(db, Template(**payload))

    def list_templates(
        self,
        db: Session,
        *,
        category: str | None = None,
        template_type: str | None = None,
        enabled: bool | None = True,
    ) -> list[TemplateRecord]:
        self.ensure_seeded(db)
        templates = template_repository.list_templates(
            db,
            category=category,
            template_type=template_type,
            enabled=enabled,
        )
        return [self.to_record(template) for template in templates]

    def get_template(self, db: Session, template_id: str) -> TemplateRecord | None:
        self.ensure_seeded(db)
        template = template_repository.get_template(db, template_id)
        if template is None:
            return None
        return self.to_record(template)

    def create_template(self, db: Session, payload: TemplateCreateRequest) -> TemplateRecord:
        template = Template(**payload.model_dump())
        return self.to_record(template_repository.create_template(db, template))

    def update_template(self, db: Session, template_id: str, payload: TemplateUpdateRequest) -> TemplateRecord | None:
        template = template_repository.get_template(db, template_id)
        if template is None:
            return None
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(template, field, value)
        return self.to_record(template_repository.update_template(db, template))

    def delete_template(self, db: Session, template_id: str) -> bool:
        template = template_repository.get_template(db, template_id)
        if template is None:
            return False
        template_repository.delete_template(db, template)
        return True

    def to_record(self, template: Template) -> TemplateRecord:
        return TemplateRecord(
            id=template.id,
            template_type=template.template_type,
            category=template.category,
            title=template.title,
            summary=template.summary,
            content=template.content,
            enabled=template.enabled,
        )


template_service = TemplateService()

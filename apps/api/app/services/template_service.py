from app.schemas.templates import TemplateRecord
from app.services.template_seed import DEFAULT_TEMPLATES


class TemplateService:
    def list_templates(self, category: str | None = None) -> list[TemplateRecord]:
        if not category:
            return DEFAULT_TEMPLATES
        return [template for template in DEFAULT_TEMPLATES if template.category == category]


template_service = TemplateService()

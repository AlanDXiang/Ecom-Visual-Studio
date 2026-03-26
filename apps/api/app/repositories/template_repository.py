from sqlalchemy.orm import Session

from app.db.models import Template


class TemplateRepository:
    def list_templates(
        self,
        db: Session,
        *,
        category: str | None = None,
        template_type: str | None = None,
        enabled: bool | None = True,
    ) -> list[Template]:
        query = db.query(Template).order_by(Template.created_at.desc())
        if category:
            query = query.filter(Template.category == category)
        if template_type:
            query = query.filter(Template.template_type == template_type)
        if enabled is not None:
            query = query.filter(Template.enabled.is_(enabled))
        return query.all()

    def get_template(self, db: Session, template_id: str) -> Template | None:
        return db.query(Template).filter(Template.id == template_id).first()

    def create_template(self, db: Session, template: Template) -> Template:
        db.add(template)
        db.commit()
        db.refresh(template)
        return template

    def update_template(self, db: Session, template: Template) -> Template:
        db.add(template)
        db.commit()
        db.refresh(template)
        return template

    def delete_template(self, db: Session, template: Template) -> None:
        db.delete(template)
        db.commit()


template_repository = TemplateRepository()

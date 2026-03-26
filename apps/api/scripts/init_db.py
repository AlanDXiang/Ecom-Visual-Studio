from app.db.base import Base
from app.db import models  # noqa: F401
from app.db.session import SessionLocal, engine
from app.services.template_service import template_service


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        template_service.ensure_seeded(db)
    print("Database schema initialized.")

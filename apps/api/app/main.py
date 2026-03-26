from fastapi import FastAPI

from app.api.routes.assets import router as assets_router
from app.api.routes.models import router as models_router
from app.api.routes.tasks import router as tasks_router
from app.api.routes.templates import router as templates_router
from app.core.config import settings



def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="API for Ecom Visual Studio MVP",
    )

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(tasks_router, prefix="/api/tasks", tags=["tasks"])
    app.include_router(models_router, prefix="/api/models", tags=["models"])
    app.include_router(assets_router, prefix="/api/assets", tags=["assets"])
    app.include_router(templates_router, prefix="/api/templates", tags=["templates"])
    return app


app = create_app()

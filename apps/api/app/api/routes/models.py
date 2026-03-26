from fastapi import APIRouter

from app.schemas.models import ModelConfigListResponse
from app.services.model_gateway import list_model_configs

router = APIRouter()


@router.get("", response_model=ModelConfigListResponse)
async def get_model_configs() -> ModelConfigListResponse:
    return ModelConfigListResponse(items=list_model_configs())


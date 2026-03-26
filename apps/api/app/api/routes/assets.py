from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.assets import AssetUploadResponse
from app.services.asset_service import asset_service

router = APIRouter()


@router.post('/upload', response_model=AssetUploadResponse)
async def upload_asset(file: UploadFile = File(...), db: Session = Depends(get_db)) -> AssetUploadResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail='File name is required')
    asset = asset_service.upload_file(db, file)
    return AssetUploadResponse(asset=asset)

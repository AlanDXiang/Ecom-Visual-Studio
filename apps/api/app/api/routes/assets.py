from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.assets import AssetDetailResponse, AssetListResponse, AssetUploadResponse
from app.services.asset_service import asset_service

router = APIRouter()


@router.get('', response_model=AssetListResponse)
async def list_assets(asset_type: str | None = Query(default=None), db: Session = Depends(get_db)) -> AssetListResponse:
    return AssetListResponse(items=asset_service.list_assets(db, asset_type))


@router.post('/upload', response_model=AssetUploadResponse)
async def upload_asset(file: UploadFile = File(...), db: Session = Depends(get_db)) -> AssetUploadResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail='File name is required')
    asset = asset_service.upload_file(db, file)
    return AssetUploadResponse(asset=asset)


@router.get('/{asset_id}', response_model=AssetDetailResponse)
async def get_asset(asset_id: str, db: Session = Depends(get_db)) -> AssetDetailResponse:
    asset = asset_service.get_asset(db, asset_id)
    if asset is None:
        raise HTTPException(status_code=404, detail='Asset not found')
    return AssetDetailResponse(asset=asset)


@router.get('/{asset_id}/download')
async def download_asset(asset_id: str, db: Session = Depends(get_db)) -> FileResponse:
    path = asset_service.get_asset_file_path(db, asset_id)
    if path is None or not Path(path).exists():
        raise HTTPException(status_code=404, detail='Asset file not found')
    return FileResponse(path=path, filename=path.name)

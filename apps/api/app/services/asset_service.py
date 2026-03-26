import hashlib
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models import Asset
from app.repositories.asset_repository import asset_repository
from app.schemas.assets import AssetRecord


class AssetService:
    def upload_file(self, db: Session, file: UploadFile, asset_type: str = "original_image") -> AssetRecord:
        storage_root = settings.local_storage_path / "uploads"
        storage_root.mkdir(parents=True, exist_ok=True)

        suffix = Path(file.filename or "upload.bin").suffix or ".bin"
        asset_id = str(uuid4())
        file_name = file.filename or f"{asset_id}{suffix}"
        storage_name = f"{asset_id}{suffix}"
        target_path = storage_root / storage_name

        content = file.file.read()
        target_path.write_bytes(content)
        sha256 = hashlib.sha256(content).hexdigest()

        asset = Asset(
            id=asset_id,
            asset_type=asset_type,
            file_name=file_name,
            mime_type=file.content_type or "application/octet-stream",
            storage_provider="local",
            storage_key=str(target_path),
            file_size=len(content),
            sha256=sha256,
            is_deleted=False,
        )
        asset_repository.create_asset(db, asset)
        return self.to_record(asset)

    def list_assets(self, db: Session, asset_type: str | None = None) -> list[AssetRecord]:
        return [self.to_record(asset) for asset in asset_repository.list_assets(db, asset_type)]

    def get_asset(self, db: Session, asset_id: str) -> AssetRecord | None:
        asset = asset_repository.get_asset(db, asset_id)
        if asset is None:
            return None
        return self.to_record(asset)

    def get_asset_file_path(self, db: Session, asset_id: str) -> Path | None:
        asset = asset_repository.get_asset(db, asset_id)
        if asset is None:
            return None
        return Path(asset.storage_key)

    def to_record(self, asset: Asset) -> AssetRecord:
        return AssetRecord(
            id=asset.id,
            file_name=asset.file_name,
            mime_type=asset.mime_type,
            asset_type=asset.asset_type,
            storage_provider=asset.storage_provider,
            storage_key=asset.storage_key,
            file_size=asset.file_size,
            public_url=f"/api/assets/{asset.id}/download",
        )


asset_service = AssetService()

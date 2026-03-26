from sqlalchemy.orm import Session

from app.db.models import Asset


class AssetRepository:
    def create_asset(self, db: Session, asset: Asset) -> Asset:
        db.add(asset)
        db.commit()
        db.refresh(asset)
        return asset

    def get_asset(self, db: Session, asset_id: str) -> Asset | None:
        return db.query(Asset).filter(Asset.id == asset_id, Asset.is_deleted.is_(False)).first()


asset_repository = AssetRepository()

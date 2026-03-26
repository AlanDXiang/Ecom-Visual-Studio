from pydantic import BaseModel


class AssetRecord(BaseModel):
    id: str
    file_name: str
    mime_type: str
    asset_type: str
    storage_provider: str
    storage_key: str
    file_size: int | None = None
    public_url: str


class AssetUploadResponse(BaseModel):
    asset: AssetRecord


class AssetDetailResponse(BaseModel):
    asset: AssetRecord


class AssetListResponse(BaseModel):
    items: list[AssetRecord]

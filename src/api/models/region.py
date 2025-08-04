"""Region-related Pydantic models."""

from pydantic import BaseModel
from typing import List


class RegionInfo(BaseModel):
    """Basic region information."""
    desa: str
    kecamatan: str
    kab_kota: str
    provinsi: str


class RegionInfoWithCount(BaseModel):
    """Region information with hotel count."""
    desa: str
    kecamatan: str
    kab_kota: str
    provinsi: str
    hotel_count: int


class RegionSearchResponse(BaseModel):
    """Response model for region search."""
    region: RegionInfo
    hotels: List["HotelInfo"] 
"""Autocomplete response model."""

from pydantic import BaseModel
from typing import List

from .region import RegionInfoWithCount
from .landmark import LandmarkInfoWithCount
from .hotel import HotelInfo


class AutocompleteResponse(BaseModel):
    """Response model for autocomplete endpoint."""
    regions: List[RegionInfoWithCount]
    landmarks: List[LandmarkInfoWithCount]
    hotels: List[HotelInfo] 
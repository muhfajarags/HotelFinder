"""Landmark-related Pydantic models."""

from pydantic import BaseModel
from typing import List


class LandmarkInfo(BaseModel):
    """Basic landmark information."""
    name: str
    leisure: str


class LandmarkInfoWithCount(BaseModel):
    """Landmark information with hotel count."""
    name: str
    leisure: str
    hotel_count: int


class LandmarkSearchResponse(BaseModel):
    """Response model for landmark search."""
    landmark: dict
    hotels: List["HotelInfo"] 
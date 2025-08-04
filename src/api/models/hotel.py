"""Hotel-related Pydantic models."""

from pydantic import BaseModel


class HotelInfo(BaseModel):
    """Basic hotel information."""
    name: str
    tourism: str


class HotelSearchResponse(BaseModel):
    """Response model for hotel search."""
    hotel: dict 
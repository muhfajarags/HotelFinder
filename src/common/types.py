"""Shared type hints and constants for the ETL and API project."""

from typing import Dict, List, Any, Optional, Union
from typing_extensions import TypedDict

# Type aliases
JSON = Dict[str, Any]
Coordinates = List[float]  # [longitude, latitude]
GeometryDict = Dict[str, Any]

# Indonesian provinces with their ISO codes
INDONESIAN_PROVINCES = [
    {"name": "Bali", "iso": "ID-BA"}
]

# Landmark categories
LANDMARK_CATEGORIES = [
    "Park", "Beach", "Destination", "Museum", 
    "Temple", "Restaurant", "Shopping", "Historical"
]

# TypedDict definitions
class ProvinceInfo(TypedDict):
    name: str
    iso: str

class RegionInfo(TypedDict):
    desa: str
    kecamatan: str
    kab_kota: str
    provinsi: str

class HotelInfo(TypedDict):
    name: str
    tourism: str
    location: str

class LandmarkInfo(TypedDict):
    name: str
    leisure: str
    location: str 
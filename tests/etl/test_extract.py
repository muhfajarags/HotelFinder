"""Tests for ETL extract modules."""

import pytest
from src.etl.extract.overpass import OverpassExtractor
from src.etl.extract.geojson import GeoJSONExtractor


def test_overpass_extractor_initialization():
    """Test OverpassExtractor initialization."""
    extractor = OverpassExtractor()
    assert extractor is not None
    assert extractor.overpass_url is not None


def test_geojson_extractor_initialization():
    """Test GeoJSONExtractor initialization."""
    extractor = GeoJSONExtractor()
    assert extractor is not None
    assert extractor.gadm_url is not None


def test_osm_to_geojson_element():
    """Test OSM to GeoJSON conversion."""
    extractor = OverpassExtractor()
    element = {
        "id": 123456,
        "type": "node",
        "lat": -8.7261,
        "lon": 115.1804,
        "tags": {"name": "Test Hotel", "tourism": "hotel"}
    }
    
    feature = extractor._osm_to_geojson_element(element, "hotel")
    assert feature is not None
    assert feature["type"] == "Feature"
    assert feature["geometry"]["type"] == "Point"
    assert feature["geometry"]["coordinates"] == [115.1804, -8.7261] 
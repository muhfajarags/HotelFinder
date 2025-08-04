"""Pytest configuration and fixtures."""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


@pytest.fixture
def sample_hotel_data():
    """Sample hotel data for testing."""
    return {
        "id": 123456,
        "type": "node",
        "lat": -8.7261,
        "lon": 115.1804,
        "tags": {
            "name": "Kuta Beach Hotel",
            "tourism": "hotel"
        }
    }


@pytest.fixture
def sample_landmark_data():
    """Sample landmark data for testing."""
    return {
        "id": 789012,
        "type": "node",
        "lat": -8.7261,
        "lon": 115.1804,
        "tags": {
            "name": "Kuta Beach",
            "natural": "beach"
        }
    }


@pytest.fixture
def sample_region_data():
    """Sample region data for testing."""
    return {
        "type": "Feature",
        "properties": {
            "GID_4": "IDN.1.1.1.1",
            "NAME_1": "Bali",
            "NAME_2": "Badung",
            "NAME_3": "Kuta",
            "NAME_4": "Kuta"
        },
        "geometry": {
            "type": "Polygon",
            "coordinates": [[[115.1, -8.7], [115.2, -8.7], [115.2, -8.8], [115.1, -8.8], [115.1, -8.7]]]
        }
    } 
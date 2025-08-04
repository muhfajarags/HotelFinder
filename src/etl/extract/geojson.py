"""GeoJSON data extraction module."""

import requests
import logging
from typing import Dict, Any, Optional
from datetime import datetime

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings
from src.common.exceptions import ExtractionError


class GeoJSONExtractor:
    """Extract GeoJSON data from GADM."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.gadm_url = settings.gadm_url
        self.gadm_version = settings.gadm_version
    
    def extract_regions(self) -> Dict[str, Any]:
        """
        Extract GADM level 4 regions data.
        
        Returns:
            GeoJSON data containing administrative boundaries
        """
        try:
            self.logger.info("🗺️ Downloading GADM level 4 regions data...")
            
            response = requests.get(
                self.gadm_url,
                timeout=600  # 10 minutes timeout for large file
            )
            response.raise_for_status()
            
            regions_data = response.json()
            self.logger.info(f"✓ GADM level 4 regions data downloaded successfully: {len(regions_data.get('features', []))} features")
            
            return regions_data
            
        except requests.RequestException as e:
            error_msg = f"Failed to download GADM regions data: {e}"
            self.logger.error(f"❌ {error_msg}")
            raise ExtractionError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error downloading GADM regions data: {e}"
            self.logger.error(f"❌ {error_msg}")
            raise ExtractionError(error_msg) 
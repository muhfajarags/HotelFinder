"""Main data transformer that coordinates all transformation modules."""

import logging
from typing import Dict, Any

from .regions import RegionTransformer
from .hotels import HotelTransformer
from .landmarks import LandmarkTransformer
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.common.exceptions import TransformationError


class DataTransformer:
    """Main data transformer that coordinates all transformation modules."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.region_transformer = RegionTransformer()
        self.hotel_transformer = HotelTransformer()
        self.landmark_transformer = LandmarkTransformer()
    
    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transform all data types.
        
        Args:
            data: Dictionary containing regions_data, hotels, and landmarks
            
        Returns:
            Transformed data ready for loading
        """
        try:
            self.logger.info("Starting data transformation...")
            
            # Transform regions
            regions = self.region_transformer.transform(data.get("regions_data", {}))
            
            # Transform hotels
            hotels = self.hotel_transformer.transform(data.get("hotels", []))
            
            # Transform landmarks (need hotels for proximity calculations)
            landmarks = self.landmark_transformer.transform(
                data.get("landmarks", []), 
                data.get("hotels", [])
            )
            
            transformed_data = {
                "regions": regions,
                "hotels": hotels,
                "landmarks": landmarks
            }
            
            self.logger.info("Data transformation completed successfully")
            return transformed_data
            
        except Exception as e:
            self.logger.error(f"Error during data transformation: {e}")
            raise TransformationError(f"Failed to transform data: {e}") 
"""Main ETL pipeline execution."""

import logging
from datetime import datetime
from typing import Dict, Any

from .extract import OverpassExtractor, GeoJSONExtractor
from .transform import DataTransformer
from .load import ElasticsearchLoader
from .utils.logging import setup_logging, safe_log
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.config.settings import settings


class ETLPipeline:
    """Main ETL pipeline class."""
    
    def __init__(self):
        self.logger = setup_logging()
        self.extractor = OverpassExtractor()
        self.geojson_extractor = GeoJSONExtractor()
        self.transformer = DataTransformer()
        self.loader = ElasticsearchLoader()
    
    def run(self) -> Dict[str, Any]:
        """Execute the complete ETL pipeline."""
        start_time = datetime.now()
        
        self.logger.info("="*80)
        safe_log(self.logger, 'info', f"🚀 ETL PIPELINE STARTED at {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info("="*80)
        
        try:
            # Extract data
            extraction_start = datetime.now()
            safe_log(self.logger, 'info', "📥 Starting data extraction phase...")
            
            # Extract GeoJSON regions
            regions_data = self.geojson_extractor.extract_regions()
            
            # Extract Overpass data
            hotels = self.extractor.extract_hotels()
            landmarks = self.extractor.extract_landmarks()
            
            extraction_time = datetime.now() - extraction_start
            safe_log(self.logger, 'info', f"✓ Data extraction completed in {extraction_time}")
            
            # Transform data
            transformation_start = datetime.now()
            safe_log(self.logger, 'info', "🔄 Starting data transformation phase...")
            
            transformed_data = self.transformer.transform({
                "regions_data": regions_data,
                "hotels": hotels,
                "landmarks": landmarks
            })
            
            transformation_time = datetime.now() - transformation_start
            safe_log(self.logger, 'info', f"✓ Data transformation completed in {transformation_time}")
            
            # Load data
            loading_start = datetime.now()
            safe_log(self.logger, 'info', "📤 Starting data loading phase...")
            
            self.loader.load(transformed_data)
            
            loading_time = datetime.now() - loading_start
            safe_log(self.logger, 'info', f"✓ Data loading completed in {loading_time}")
            
            # Calculate total time
            total_time = datetime.now() - start_time
            end_time = datetime.now()
            
            # Final summary
            self.logger.info("="*80)
            safe_log(self.logger, 'info', "🎉 ETL PIPELINE COMPLETED SUCCESSFULLY!")
            safe_log(self.logger, 'info', f"📅 Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
            safe_log(self.logger, 'info', f"📅 Ended: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
            safe_log(self.logger, 'info', f"⏱️ Total execution time: {total_time}")
            safe_log(self.logger, 'info', f"⏱️ Extraction time: {extraction_time}")
            safe_log(self.logger, 'info', f"⏱️ Transformation time: {transformation_time}")
            safe_log(self.logger, 'info', f"⏱️ Loading time: {loading_time}")
            
            # Data summary
            safe_log(self.logger, 'info', f"📊 Total hotels processed: {len(hotels):,}")
            safe_log(self.logger, 'info', f"📊 Total landmarks processed: {len(landmarks):,}")
            safe_log(self.logger, 'info', f"📊 Total regions processed: {len(regions_data.get('features', [])):,}")
            
            self.logger.info("="*80)
            
            return {
                "success": True,
                "total_time": str(total_time),
                "hotels_count": len(hotels),
                "landmarks_count": len(landmarks),
                "regions_count": len(regions_data.get('features', []))
            }
            
        except Exception as e:
            end_time = datetime.now()
            total_time = end_time - start_time
            
            self.logger.error("="*80)
            safe_log(self.logger, 'error', "❌ ETL PIPELINE FAILED!")
            safe_log(self.logger, 'error', f"📅 Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
            safe_log(self.logger, 'error', f"📅 Failed at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
            safe_log(self.logger, 'error', f"⏱️ Time before failure: {total_time}")
            safe_log(self.logger, 'error', f"🔥 Error: {e}")
            self.logger.error("="*80)
            raise


def main():
    """Main function to execute the ETL pipeline."""
    pipeline = ETLPipeline()
    return pipeline.run()


if __name__ == "__main__":
    main() 
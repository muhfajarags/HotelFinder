"""Overpass API data extraction module."""

import requests
import time
import logging
from typing import Dict, List, Any, Set
from datetime import datetime

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings
from src.common.exceptions import OverpassAPIError
from src.common.types import INDONESIAN_PROVINCES, LANDMARK_CATEGORIES


class OverpassExtractor:
    """Extract data from Overpass API."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.overpass_url = settings.overpass_url
        self.timeout = settings.overpass_timeout
        
        # Query templates for landmarks
        self.landmark_query_templates = self._create_landmark_query_templates()
    
    def _create_landmark_query_templates(self):
        """Create landmark query templates with configurable timeout."""
        timeout = settings.overpass_timeout
        return {
            "Park": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["leisure"="park"]["name"](area.province);
              way["leisure"="park"]["name"](area.province);
              relation["leisure"="park"]["name"](area.province);
            );
            out center;
            """,
            "Beach": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["natural"="beach"]["name"](area.province);
              way["natural"="beach"]["name"](area.province);
              relation["natural"="beach"]["name"](area.province);
            );
            out center;
            """,
            "Destination": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["tourism"="attraction"]["name"](area.province);
              way["tourism"="attraction"]["name"](area.province);
              relation["tourism"="attraction"]["name"](area.province);
            );
            out center;
            """,
            "Museum": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["tourism"="museum"]["name"](area.province);
              way["tourism"="museum"]["name"](area.province);
              relation["tourism"="museum"]["name"](area.province);
            );
            out center;
            """,
            "Temple": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["amenity"="place_of_worship"]["name"](area.province);
              way["amenity"="place_of_worship"]["name"](area.province);
              relation["amenity"="place_of_worship"]["name"](area.province);
            );
            out center;
            """,
            "Restaurant": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["amenity"="restaurant"]["name"](area.province);
              way["amenity"="restaurant"]["name"](area.province);
              relation["amenity"="restaurant"]["name"](area.province);
            );
            out center;
            """,
            "Shopping": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["shop"]["name"](area.province);
              way["shop"]["name"](area.province);
              relation["shop"]["name"](area.province);
            );
            out center;
            """,
            "Historical": f"""
            [out:json][timeout:{timeout}];
            area["ISO3166-2"]="{{province_iso}}"][admin_level=4]->.province;
            (
              node["historic"]["name"](area.province);
              way["historic"]["name"](area.province);
              relation["historic"]["name"](area.province);
            );
            out center;
            """
        }
    
    def make_http_request_with_retry(self, url: str, method: str = 'GET', data: Dict = None, 
                                   max_retries: int = 3, retry_delay: int = 30) -> requests.Response:
        """Make HTTP request with retry logic."""
        for attempt in range(max_retries):
            try:
                if method.upper() == 'POST':
                    response = requests.post(url, data=data, timeout=self.timeout)
                else:
                    response = requests.get(url, timeout=self.timeout)
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                if attempt < max_retries - 1:
                    self.logger.warning(f"HTTP request failed (attempt {attempt + 1}/{max_retries}) for {url}: {e}")
                    self.logger.info(f"Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                else:
                    self.logger.error(f"HTTP request failed after {max_retries} attempts for {url}: {e}")
                    raise
        return None
    
    def make_overpass_request(self, query: str, province_name: str = "", data_type: str = "", 
                            max_retries: int = 3, retry_delay: int = 30) -> Dict:
        """Make request to Overpass API with retry logic and detailed error logging."""
        context = f"{data_type} data for {province_name}" if province_name and data_type else "Overpass API"
        
        for attempt in range(max_retries):
            try:
                response = self.make_http_request_with_retry(
                    self.overpass_url, 
                    method='POST', 
                    data={"data": query}, 
                    max_retries=1,  # Single attempt per retry cycle
                    timeout=self.timeout
                )
                return response.json()
            except requests.RequestException as e:
                if attempt < max_retries - 1:
                    self.logger.warning(f"Failed to fetch {context} (attempt {attempt + 1}/{max_retries}): {e}")
                    self.logger.info(f"Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                else:
                    self.logger.error(f"Failed to fetch {context} after {max_retries} attempts: {e}")
                    raise OverpassAPIError(f"Failed to fetch {context}: {e}")
        return {}
    
    def extract_hotels(self) -> List[Dict[str, Any]]:
        """Extract hotel data from all Indonesian provinces."""
        all_hotel_elements = []
        failed_provinces = []
        
        total_provinces = len(INDONESIAN_PROVINCES)
        self.logger.info(f"Will process {total_provinces} provinces for hotel data")
        
        for idx, province in enumerate(INDONESIAN_PROVINCES, 1):
            province_name = province["name"]
            province_iso = province["iso"]
            
            self.logger.info(f"Processing province {idx}/{total_provinces}: {province_name} ({province_iso})")
            
            # Fetch hotel data for current province
            hotel_query = f"""
            [out:json][timeout:{settings.overpass_timeout}];
            area["ISO3166-2"="{province_iso}"][admin_level=4]->.province;
            (
              node["tourism"~"hotel|motel|guest_house|hostel|chalet|resort|apartment|bed_and_breakfast|camp_site|caravan_site"]["name"](area.province);
              way["tourism"~"hotel|motel|guest_house|hostel|chalet|resort|apartment|bed_and_breakfast|camp_site|caravan_site"]["name"](area.province);
              relation["tourism"~"hotel|motel|guest_house|hostel|chalet|resort|apartment|bed_and_breakfast|camp_site|caravan_site"]["name"](area.province);
              node["amenity"="hotel"]["name"](area.province);
              way["amenity"="hotel"]["name"](area.province);
              relation["amenity"="hotel"]["name"](area.province);
            );
            out center;
            """
            
            try:
                self.logger.info(f"Fetching hotels for {province_name}...")
                hotel_data = self.make_overpass_request(
                    hotel_query, 
                    province_name=province_name, 
                    data_type="hotel",
                    max_retries=settings.overpass_max_retries,
                    retry_delay=settings.overpass_retry_delay
                )
                province_hotel_elements = hotel_data.get("elements", [])
                
                # Validate that elements is a list
                if not isinstance(province_hotel_elements, list):
                    self.logger.warning(f"Invalid hotel elements format for {province_name}: {type(province_hotel_elements)}")
                    province_hotel_elements = []
                
                all_hotel_elements.extend(province_hotel_elements)
                self.logger.info(f"Successfully fetched {len(province_hotel_elements)} hotels from {province_name}")
                
                time.sleep(settings.overpass_rate_limit_delay)  # Rate limiting delay between provinces
            except Exception as e:
                error_info = {
                    "province_name": province_name,
                    "province_iso": province_iso,
                    "data_type": "hotel",
                    "error": str(e)
                }
                failed_provinces.append(error_info)
                self.logger.error(f"Failed to extract hotel data from {province_name} ({province_iso}): {e}")
                continue
        
        self.logger.info(f"Hotel extraction completed: {len(all_hotel_elements)} total hotels")
        if failed_provinces:
            self.logger.warning(f"Failed to extract hotels from {len(failed_provinces)} provinces")
        
        return all_hotel_elements
    
    def extract_landmarks(self) -> List[Dict[str, Any]]:
        """Extract landmark data from all Indonesian provinces."""
        landmark_data = {"type": "FeatureCollection", "features": []}
        failed_landmarks = []
        
        total_provinces = len(INDONESIAN_PROVINCES)
        total_landmark_categories = len(self.landmark_query_templates)
        
        self.logger.info(f"Will process {total_provinces} provinces with {total_landmark_categories} landmark categories")
        
        for idx, province in enumerate(INDONESIAN_PROVINCES, 1):
            province_name = province["name"]
            province_iso = province["iso"]
            
            self.logger.info(f"Processing province {idx}/{total_provinces}: {province_name} ({province_iso})")
            
            # Fetch landmark data for current province
            for category, query_template in self.landmark_query_templates.items():
                self.logger.info(f"Fetching {category} landmarks for {province_name}...")
                query = query_template.format(province_iso=province_iso)
                
                try:
                    data = self.make_overpass_request(
                        query,
                        province_name=province_name,
                        data_type=f"{category} landmark",
                        max_retries=settings.overpass_max_retries,
                        retry_delay=settings.overpass_retry_delay
                    )
                    elements = data.get("elements", [])
                    successful_features = 0
                    
                    # Validate that elements is a list
                    if not isinstance(elements, list):
                        self.logger.warning(f"Invalid elements format for {category} in {province_name}: {type(elements)}")
                        elements = []
                    
                    for element in elements:
                        if not isinstance(element, dict):
                            self.logger.warning(f"Invalid element format for {category} in {province_name}: {type(element)}")
                            continue
                        
                        try:
                            feature = self._osm_to_geojson_element(element, category)
                            if feature:
                                landmark_data["features"].append(feature)
                                successful_features += 1
                        except Exception as element_error:
                            self.logger.warning(f"Failed to process element for {category} in {province_name}: {element_error}")
                            continue
                    
                    self.logger.info(f"Successfully fetched {successful_features} {category} landmarks from {province_name}")
                    time.sleep(8)  # Rate limiting delay between landmark categories
                    
                except Exception as e:
                    error_info = {
                        "province_name": province_name,
                        "province_iso": province_iso,
                        "data_type": f"{category} landmark",
                        "error": str(e)
                    }
                    failed_landmarks.append(error_info)
                    self.logger.error(f"Failed to fetch {category} landmarks from {province_name} ({province_iso}): {e}")
                    continue
            
            # Additional delay between provinces
            if idx < total_provinces:
                self.logger.info(f"Completed {province_name}. Waiting before next province...")
                time.sleep(15)
        
        self.logger.info(f"Landmark extraction completed: {len(landmark_data['features'])} total landmarks")
        if failed_landmarks:
            self.logger.warning(f"Failed to extract landmarks from {len(failed_landmarks)} categories")
        
        return landmark_data["features"]
    
    def _osm_to_geojson_element(self, element: Dict[str, Any], category: str) -> Dict[str, Any]:
        """Convert OSM element to GeoJSON feature."""
        lon = element.get("lon") or element.get("center", {}).get("lon")
        lat = element.get("lat") or element.get("center", {}).get("lat")

        if not lon or not lat:
            return None

        return {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [lon, lat]
            },
            "properties": {
                "id": element["id"],
                "type": element["type"],
                "tags": element.get("tags", {}),
                "category": category
            }
        } 
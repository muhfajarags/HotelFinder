"""Autocomplete endpoint router."""

from fastapi import APIRouter, HTTPException, Query
from elasticsearch import Elasticsearch
import logging

from ..models.autocomplete import AutocompleteResponse
from ..utils.elasticsearch import check_elasticsearch_connection, safe_get_source, get_elasticsearch_client
from ..utils.query_builder import build_autocomplete_query
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings

router = APIRouter(prefix="/autocomplete", tags=["autocomplete"])
logger = logging.getLogger(__name__)


@router.get("/", response_model=AutocompleteResponse)
async def autocomplete(q: str = Query(..., min_length=1, description="Search query for autocomplete")):
    """
    Autocomplete endpoint returning top 3 regions, landmarks, and hotels with similarity-based ranking
    
    Args:
        q: Search query string
        
    Returns:
        JSON with top 3 regions (with hotel counts), landmarks (with hotel counts), and hotels
    """
    if not check_elasticsearch_connection():
        raise HTTPException(status_code=503, detail="Elasticsearch service unavailable")
    
    try:
        es = get_elasticsearch_client()
        
        # Search regions
        region_query = build_autocomplete_query(q, size=3)
        region_query["_source"] = ["desa", "kecamatan", "kab_kota", "provinsi", "hotel_ids", "HOTEL_IN_DESA_COUNT"]
        region_response = es.search(index="regions", body=region_query)
        
        # Search landmarks  
        landmark_query = build_autocomplete_query(q, size=3)
        landmark_query["_source"] = ["name", "leisure", "near_hotel_10km_count"]
        landmark_response = es.search(index="landmarks", body=landmark_query)
        
        # Search hotels
        hotel_query = build_autocomplete_query(q, size=3)
        hotel_query["_source"] = ["name", "tourism"]
        hotel_response = es.search(index="hotels", body=hotel_query)
        
        # Process results
        region_suggestions = []
        for hit in region_response.get("hits", {}).get("hits", []):
            src = safe_get_source(hit)
            region_suggestions.append({
                "desa": src.get("desa", ""),
                "kecamatan": src.get("kecamatan", ""),
                "kab_kota": src.get("kab_kota", ""),
                "provinsi": src.get("provinsi", ""),
                "hotel_count": src.get("HOTEL_IN_DESA_COUNT", 0)
            })
        
        landmark_suggestions = []
        for hit in landmark_response.get("hits", {}).get("hits", []):
            src = safe_get_source(hit)
            landmark_suggestions.append({
                "name": src.get("name", ""),
                "leisure": src.get("leisure", ""),
                "hotel_count": src.get("near_hotel_10km_count", 0)
            })
        
        hotel_suggestions = []
        for hit in hotel_response.get("hits", {}).get("hits", []):
            src = safe_get_source(hit)
            hotel_suggestions.append({
                "name": src.get("name", ""),
                "tourism": src.get("tourism", "")
            })
        
        return {
            "regions": region_suggestions,
            "landmarks": landmark_suggestions,
            "hotels": hotel_suggestions
        }
        
    except Exception as e:
        logger.error(f"Error in autocomplete endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}") 
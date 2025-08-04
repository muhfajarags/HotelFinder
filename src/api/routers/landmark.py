"""Landmark search endpoint router."""

from fastapi import APIRouter, HTTPException, Query
from elasticsearch import Elasticsearch
import logging

from ..models.landmark import LandmarkSearchResponse
from ..utils.elasticsearch import check_elasticsearch_connection, safe_get_source, get_elasticsearch_client
from ..utils.query_builder import build_exact_search_query
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings

router = APIRouter(prefix="/landmarksearch", tags=["landmark"])
logger = logging.getLogger(__name__)


@router.get("/", response_model=LandmarkSearchResponse)
async def search_landmark(q: str = Query(..., min_length=1, description="Exact landmark name search query")):
    """
    Search for exact landmark match and return nearby hotels within 10km
    
    Args:
        q: Exact landmark name search query
        
    Returns:
        Complete landmark information and list of nearby hotels
    """
    if not check_elasticsearch_connection():
        raise HTTPException(status_code=503, detail="Elasticsearch service unavailable")
    
    try:
        es = get_elasticsearch_client()
        
        # Search for exact landmark
        landmark_query = build_exact_search_query(q)
        landmark_query["_source"] = ["name", "leisure", "location", "near_hotel_10km_id", "near_hotel_10km_count"]
        
        landmark_response = es.search(index="landmarks", body=landmark_query)
        landmark_hits = landmark_response.get("hits", {}).get("hits", [])
        
        if not landmark_hits:
            raise HTTPException(status_code=404, detail="Landmark not found")
        
        # Get the best match (highest score)
        best_match = landmark_hits[0]
        landmark_data = safe_get_source(best_match)
        hotel_ids = landmark_data.get("near_hotel_10km_id", [])
        
        # Get nearby hotels using mget
        hotels = []
        if hotel_ids:
            try:
                hotel_docs = [{"_index": "hotels", "_id": str(hotel_id)} for hotel_id in hotel_ids]
                hotel_response = es.mget(body={"docs": hotel_docs})
                
                for doc in hotel_response.get("docs", []):
                    if doc.get("found"):
                        src = safe_get_source(doc)
                        hotels.append({
                            "name": src.get("name", ""),
                            "tourism": src.get("tourism", "")
                        })
            except Exception as hotel_error:
                logger.warning(f"Error fetching hotels for landmark: {hotel_error}")
        
        return {
            "landmark": {
                "name": landmark_data.get("name", ""),
                "leisure": landmark_data.get("leisure", ""),
                "location": landmark_data.get("location", ""),
                "hotel_count_within_10km": landmark_data.get("near_hotel_10km_count", 0)
            },
            "hotels": hotels
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in landmark search endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}") 
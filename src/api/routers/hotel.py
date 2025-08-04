"""Hotel search endpoint router."""

from fastapi import APIRouter, HTTPException, Query
from elasticsearch import Elasticsearch
import logging

from ..models.hotel import HotelSearchResponse
from ..utils.elasticsearch import check_elasticsearch_connection, safe_get_source, get_elasticsearch_client
from ..utils.query_builder import build_exact_search_query
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings

router = APIRouter(prefix="/hotelsearch", tags=["hotel"])
logger = logging.getLogger(__name__)


@router.get("/", response_model=HotelSearchResponse)
async def search_hotels(q: str = Query(..., min_length=1, description="Exact hotel name search query")):
    """
    Search for exact hotel match by name
    
    Args:
        q: Exact hotel name search query
        
    Returns:
        Complete hotel information for exact match
    """
    if not check_elasticsearch_connection():
        raise HTTPException(status_code=503, detail="Elasticsearch service unavailable")
    
    try:
        es = get_elasticsearch_client()
        query = build_exact_search_query(q)
        query["_source"] = ["name", "tourism", "location"]
        
        response = es.search(index="hotels", body=query)
        hits = response.get("hits", {}).get("hits", [])
        
        if not hits:
            raise HTTPException(status_code=404, detail="Hotel not found")
        
        # Get the best match (highest score)
        best_match = hits[0]
        src = safe_get_source(best_match)
        
        return {
            "hotel": {
                "name": src.get("name", ""),
                "tourism": src.get("tourism", ""),
                "location": src.get("location", "")
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in hotel search endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}") 
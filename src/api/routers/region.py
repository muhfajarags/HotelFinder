"""Region search endpoint router."""

from fastapi import APIRouter, HTTPException, Query
from elasticsearch import Elasticsearch
import logging

from ..models.region import RegionSearchResponse
from ..utils.elasticsearch import check_elasticsearch_connection, safe_get_source, get_elasticsearch_client
from ..utils.query_builder import build_exact_search_query
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings

router = APIRouter(prefix="/regionsearch", tags=["region"])
logger = logging.getLogger(__name__)


@router.get("/", response_model=RegionSearchResponse)
async def search_region(q: str = Query(..., min_length=1, description="Exact region name search query")):
    """
    Search for exact region match and return hotels in that region
    
    Args:
        q: Exact region name search query (desa, kecamatan, or kab_kota)
        
    Returns:
        Complete region information and list of hotels in that region
    """
    if not check_elasticsearch_connection():
        raise HTTPException(status_code=503, detail="Elasticsearch service unavailable")
    
    try:
        es = get_elasticsearch_client()
        
        # Search for exact region
        region_query = build_exact_search_query(q)
        region_query["_source"] = ["desa", "kecamatan", "kab_kota", "provinsi", "hotel_ids", "HOTEL_IN_DESA_COUNT"]
        
        region_response = es.search(index="regions", body=region_query)
        region_hits = region_response.get("hits", {}).get("hits", [])
        
        if not region_hits:
            raise HTTPException(status_code=404, detail="Region not found")
        
        # Get the best match (highest score)
        best_match = region_hits[0]
        region_data = safe_get_source(best_match)
        hotel_ids = region_data.get("hotel_ids", [])
        
        # Get hotels in region using mget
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
                logger.warning(f"Error fetching hotels for region: {hotel_error}")
        
        return {
            "region": {
                "desa": region_data.get("desa", ""),
                "kecamatan": region_data.get("kecamatan", ""),
                "kab_kota": region_data.get("kab_kota", ""),
                "provinsi": region_data.get("provinsi", ""),
                "hotel_count": region_data.get("HOTEL_IN_DESA_COUNT", 0)
            },
            "hotels": hotels
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in region search endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}") 
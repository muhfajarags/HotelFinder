"""Query building utilities for API."""

from typing import List


def normalize_query(query: str) -> str:
    """Normalize query by removing extra spaces and handling comma-separated values."""
    # Take only the first part if comma-separated
    if ',' in query:
        query = query.split(',')[0].strip()
    return query.strip()


def build_autocomplete_query(query_term: str, size: int = 3) -> dict:
    """Build autocomplete query with ngram similarity."""
    query_term = normalize_query(query_term)
    q_variations = [query_term, query_term.upper(), query_term.lower(), query_term.title()]
    
    return {
        "query": {
            "bool": {
                "should": [
                    # Exact matches get highest score
                    {"term": {"name.keyword": {"value": query_term, "boost": 100}}},
                    {"term": {"desa.keyword": {"value": query_term.upper(), "boost": 100}}},
                    {"term": {"kecamatan.keyword": {"value": query_term.upper(), "boost": 100}}},
                    {"term": {"kab_kota.keyword": {"value": query_term.upper(), "boost": 100}}},
                    
                    # Prefix matches
                    {"prefix": {"name": {"value": query_term, "boost": 80}}},
                    {"prefix": {"desa": {"value": query_term.upper(), "boost": 80}}},
                    {"prefix": {"kecamatan": {"value": query_term.upper(), "boost": 80}}},
                    {"prefix": {"kab_kota": {"value": query_term.upper(), "boost": 80}}},
                    
                    # Wildcard matches for partial matching
                    *[{"wildcard": {"name": {"value": f"*{var}*", "boost": 60}}} for var in q_variations],
                    *[{"wildcard": {"desa": {"value": f"*{var}*", "boost": 60}}} for var in q_variations],
                    *[{"wildcard": {"kecamatan": {"value": f"*{var}*", "boost": 60}}} for var in q_variations],
                    *[{"wildcard": {"kab_kota": {"value": f"*{var}*", "boost": 60}}} for var in q_variations],
                    
                    # Match phrase for multi-word queries
                    {"match_phrase": {"name": {"query": query_term, "boost": 70}}},
                    {"match_phrase": {"desa": {"query": query_term.upper(), "boost": 70}}},
                    {"match_phrase": {"kecamatan": {"query": query_term.upper(), "boost": 70}}},
                    {"match_phrase": {"kab_kota": {"query": query_term.upper(), "boost": 70}}},
                    
                    # Fuzzy matches for typos
                    {"fuzzy": {"name": {"value": query_term, "fuzziness": "AUTO", "boost": 30}}},
                    {"fuzzy": {"desa": {"value": query_term.upper(), "fuzziness": "AUTO", "boost": 30}}},
                    {"fuzzy": {"kecamatan": {"value": query_term.upper(), "fuzziness": "AUTO", "boost": 30}}},
                    {"fuzzy": {"kab_kota": {"value": query_term.upper(), "fuzziness": "AUTO", "boost": 30}}},
                ]
            }
        },
        "size": size
    }


def build_exact_search_query(query_term: str) -> dict:
    """Build exact search query for precise matching."""
    query_term = normalize_query(query_term)
    q_variations = [query_term, query_term.upper(), query_term.lower(), query_term.title()]
    
    return {
        "query": {
            "bool": {
                "should": [
                    # Exact keyword matches (highest priority)
                    {"term": {"name.keyword": {"value": query_term, "boost": 1000}}},
                    {"term": {"desa.keyword": {"value": query_term.upper(), "boost": 1000}}},
                    {"term": {"kecamatan.keyword": {"value": query_term.upper(), "boost": 1000}}},
                    {"term": {"kab_kota.keyword": {"value": query_term.upper(), "boost": 1000}}},
                    
                    # Case-insensitive exact matches
                    *[{"term": {"name.keyword": {"value": var, "boost": 900}}} for var in q_variations],
                    *[{"term": {"desa.keyword": {"value": var, "boost": 900}}} for var in q_variations],
                    *[{"term": {"kecamatan.keyword": {"value": var, "boost": 900}}} for var in q_variations],
                    *[{"term": {"kab_kota.keyword": {"value": var, "boost": 900}}} for var in q_variations],
                    
                    # Match phrase for multi-word queries
                    {"match_phrase": {"name": {"query": query_term, "boost": 800}}},
                    {"match_phrase": {"desa": {"query": query_term.upper(), "boost": 800}}},
                    {"match_phrase": {"kecamatan": {"query": query_term.upper(), "boost": 800}}},
                    {"match_phrase": {"kab_kota": {"query": query_term.upper(), "boost": 800}}},
                    
                    # Wildcard as fallback
                    *[{"wildcard": {"name.keyword": {"value": f"*{var}*", "boost": 500}}} for var in q_variations],
                    *[{"wildcard": {"desa.keyword": {"value": f"*{var}*", "boost": 500}}} for var in q_variations],
                    *[{"wildcard": {"kecamatan.keyword": {"value": f"*{var}*", "boost": 500}}} for var in q_variations],
                    *[{"wildcard": {"kab_kota.keyword": {"value": f"*{var}*", "boost": 500}}} for var in q_variations],
                ]
            }
        },
        "size": 10  # Get more results to find the best match
    } 
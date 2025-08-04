"""Elasticsearch utility functions for API."""

import logging
from typing import Dict, Any
from elasticsearch import Elasticsearch

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings


def get_elasticsearch_client() -> Elasticsearch:
    """Get Elasticsearch client instance."""
    es = Elasticsearch([f"{settings.elasticsearch_protocol}://{settings.elasticsearch_host}"])
    return es


def check_elasticsearch_connection() -> bool:
    """Check if Elasticsearch is available."""
    try:
        es = Elasticsearch([f"{settings.elasticsearch_protocol}://{settings.elasticsearch_host}"])
        if not es.ping():
            raise ConnectionError("Cannot connect to Elasticsearch")
        return True
    except Exception as e:
        logger = logging.getLogger(__name__)
        logger.error(f"Elasticsearch connection error: {e}")
        return False


def safe_get_source(hit: Dict[str, Any], default_dict: Dict[str, str] = None) -> Dict[str, Any]:
    """Safely extract _source from Elasticsearch hit."""
    if default_dict is None:
        default_dict = {}
    return hit.get("_source", default_dict) 
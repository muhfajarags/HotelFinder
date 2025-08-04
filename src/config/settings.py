import os
import json
from typing import Optional, List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Elasticsearch Configuration
    elasticsearch_host: str = "localhost:9200"
    elasticsearch_protocol: str = "http"
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # Logging Configuration
    log_level: str = "INFO"
    log_file: str = "logs/etl_pipeline.log"
    
    # Overpass API Configuration
    overpass_url: str = "http://overpass-api.de/api/interpreter"
    overpass_timeout: int = 300
    overpass_rate_limit_delay: int = 10
    overpass_max_retries: int = 3
    overpass_retry_delay: int = 30
    
    # GADM Configuration
    gadm_version: str = "4.1"
    gadm_url: str = "https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_IDN_4.json"
    
    # Metadata file for incremental updates
    metadata_file: str = "etl_metadata.json"
    etl_metadata_file: str = "etl_metadata.json"
    
    # CORS Configuration
    cors_allow_origins: str = '["*"]'
    cors_allow_credentials: bool = True
    cors_allow_methods: str = '["GET", "POST", "PUT", "DELETE", "OPTIONS", "HEAD"]'
    cors_allow_headers: str = '["*"]'
    cors_expose_headers: str = '["*"]'
    
    # Docker Configuration
    elasticsearch_docker_port: int = 19200
    kibana_docker_port: int = 6001
    
    @property
    def cors_allow_origins_list(self) -> List[str]:
        """Parse CORS allow origins from JSON string."""
        try:
            return json.loads(self.cors_allow_origins)
        except (json.JSONDecodeError, TypeError):
            return ["*"]
    
    @property
    def cors_allow_methods_list(self) -> List[str]:
        """Parse CORS allow methods from JSON string."""
        try:
            return json.loads(self.cors_allow_methods)
        except (json.JSONDecodeError, TypeError):
            return ["GET", "POST", "PUT", "DELETE", "OPTIONS", "HEAD"]
    
    @property
    def cors_allow_headers_list(self) -> List[str]:
        """Parse CORS allow headers from JSON string."""
        try:
            return json.loads(self.cors_allow_headers)
        except (json.JSONDecodeError, TypeError):
            return ["*"]
    
    @property
    def cors_expose_headers_list(self) -> List[str]:
        """Parse CORS expose headers from JSON string."""
        try:
            return json.loads(self.cors_expose_headers)
        except (json.JSONDecodeError, TypeError):
            return ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings() 
#!/usr/bin/env python3
"""Script to run the FastAPI application."""

import sys
import os
import uvicorn

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from config.settings import settings

if __name__ == "__main__":
    uvicorn.run(
        "api.main:app",  # Use import string instead of app object
        host=settings.api_host,
        port=settings.api_port,
        reload=True
    ) 
"""Main FastAPI application."""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import logging

from .routers import autocomplete_router, hotel_router, landmark_router, region_router
from .middleware.cors import add_cors_middleware
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.config.settings import settings

# Create FastAPI app
app = FastAPI(
    title="Bali Tourism Data API",
    description="API for searching hotels, landmarks, and regions in Bali",
    version="2.0.0"
)

# Add CORS middleware
add_cors_middleware(app)

# Include routers
app.include_router(autocomplete_router)
app.include_router(hotel_router)
app.include_router(landmark_router)
app.include_router(region_router)

# Setup logging
logger = logging.getLogger(__name__)


@app.get("/", response_class=HTMLResponse)
@app.get("/docs", response_class=HTMLResponse)
def home():
    """Home endpoint that displays custom API documentation."""
    html_content = """
    <html>
        <head>
            <title>Bali Tourism Data API</title>
        </head>
        <body>
            <h1>Bali Tourism Data API</h1>
            <p>Berikut ini adalah daftar endpoint yang tersedia:</p>
            <ul>
                <li><strong>/autocomplete</strong>: Autocomplete untuk hotel, landmark, dan wilayah. Param: <code>q</code></li>
                <li><strong>/hotelsearch</strong>: Cari hotel berdasarkan nama persis. Param: <code>q</code></li>
                <li><strong>/landmarksearch</strong>: Cari landmark dan hotel sekitar. Param: <code>q</code></li>
                <li><strong>/regionsearch</strong>: Cari wilayah dan hotel dalam wilayah tersebut. Param: <code>q</code></li>
            </ul>
            <p>Gunakan query parameter <code>q</code> untuk melakukan pencarian pada masing-masing endpoint.</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)


@app.on_event("startup")
async def startup_event():
    """Check Elasticsearch connection on startup."""
    from .utils.elasticsearch import check_elasticsearch_connection
    
    if not check_elasticsearch_connection():
        logger.error("Failed to connect to Elasticsearch on startup")
        raise Exception("Elasticsearch connection failed")
    logger.info("API started successfully with Elasticsearch connection") 
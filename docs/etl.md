# ETL Pipeline Documentation

## Overview

The ETL (Extract, Transform, Load) pipeline processes tourism data from multiple sources and loads it into Elasticsearch for search functionality.

## Architecture

The ETL pipeline is organized into three main phases:

1. **Extract**: Fetch data from external sources
2. **Transform**: Process and clean the data
3. **Load**: Index data into Elasticsearch

## Data Sources

### 1. GADM (Global Administrative Areas)
- **Source**: GADM level 4 administrative boundaries
- **URL**: https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_IDN_4.json
- **Data**: Administrative regions (desa, kecamatan, kabupaten, provinsi)

### 2. Overpass API (OpenStreetMap)
- **Source**: OpenStreetMap data via Overpass API
- **URL**: http://overpass-api.de/api/interpreter
- **Data**: Hotels, landmarks, and points of interest

## Pipeline Components

### Extract Phase

#### OverpassExtractor
- Extracts hotel data from all Indonesian provinces
- Extracts landmark data in 8 categories:
  - Parks
  - Beaches
  - Tourist destinations
  - Museums
  - Temples
  - Restaurants
  - Shopping areas
  - Historical sites

#### GeoJSONExtractor
- Downloads GADM level 4 administrative boundaries
- Handles large file downloads with retry logic

### Transform Phase

#### RegionTransformer
- Processes GADM administrative boundaries
- Fixes invalid geometries
- Adds hotel counts and IDs for each region
- Converts to Elasticsearch-compatible format

#### HotelTransformer
- Converts OSM hotel elements to GeoJSON
- Adds location coordinates
- Cleans and validates hotel data

#### LandmarkTransformer
- Converts OSM landmark elements to GeoJSON
- Calculates nearby hotels using Haversine distance
- Adds hotel counts within 10km and 20km

#### GeometryValidator
- Validates and fixes invalid geometries
- Handles different geometry types (Point, Polygon, MultiPolygon)

### Load Phase

#### ElasticsearchLoader
- Creates Elasticsearch indices with proper mappings
- Performs bulk indexing of data
- Handles errors and retries
- Checks for existing data to avoid duplicates

## Data Flow

```
GADM Data → GeoJSONExtractor → RegionTransformer → ElasticsearchLoader
     ↓
Overpass API → OverpassExtractor → HotelTransformer → ElasticsearchLoader
     ↓
Overpass API → OverpassExtractor → LandmarkTransformer → ElasticsearchLoader
```

## Configuration

### Environment Variables

```bash
# Elasticsearch
ELASTICSEARCH_HOST=localhost:9200

# Overpass API
OVERPASS_URL=http://overpass-api.de/api/interpreter
OVERPASS_TIMEOUT=300

# GADM
GADM_VERSION=4.1
GADM_URL=https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_IDN_4.json

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/etl_pipeline.log
```

## Running the Pipeline

### Command Line
```bash
python scripts/run_etl.py
```

### Programmatic
```python
from src.etl.main import ETLPipeline

pipeline = ETLPipeline()
result = pipeline.run()
```

## Output

The pipeline creates three Elasticsearch indices:

### 1. regions
- Administrative boundaries with hotel counts
- Fields: desa, kecamatan, kab_kota, provinsi, hotel_ids, geometry

### 2. hotels
- Hotel information with locations
- Fields: name, tourism, location

### 3. landmarks
- Landmark information with nearby hotels
- Fields: name, leisure, location, near_hotel_10km_id, near_hotel_10km_count

## Error Handling

- **Retry Logic**: HTTP requests include retry mechanisms
- **Rate Limiting**: Delays between API calls to respect limits
- **Graceful Degradation**: Continues processing even if some data fails
- **Logging**: Comprehensive logging for debugging

## Performance Considerations

- **Bulk Operations**: Uses Elasticsearch bulk API for efficient indexing
- **Incremental Updates**: Checks for existing data to avoid duplicates
- **Memory Management**: Processes data in chunks to manage memory usage
- **Parallel Processing**: Can be extended for parallel data processing

## Monitoring

The pipeline provides detailed logging including:
- Processing times for each phase
- Data counts and statistics
- Error reports and failure summaries
- Success rates for different data types 
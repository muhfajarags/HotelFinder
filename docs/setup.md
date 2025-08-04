# Setup Instructions

## Prerequisites

- Python 3.8 or higher
- Elasticsearch 7.x or 8.x
- Git

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd modularized_etl_old_archive
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
cp env.example .env
```

Edit `.env` file with your configuration:

```bash
# Elasticsearch Configuration
ELASTICSEARCH_HOST=localhost:9200

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=logs/etl_pipeline.log

# Overpass API Configuration
OVERPASS_URL=http://overpass-api.de/api/interpreter
OVERPASS_TIMEOUT=300

# GADM Configuration
GADM_VERSION=4.1
GADM_URL=https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_IDN_4.json
```

### 5. Start Elasticsearch

Make sure Elasticsearch is running on your system:

```bash
# Using Docker
docker run -d --name elasticsearch -p 9200:9200 -p 9300:9300 -e "discovery.type=single-node" elasticsearch:8.11.0

# Or using system service
sudo systemctl start elasticsearch
```

## Running the Application

### 1. Run ETL Pipeline

First, run the ETL pipeline to populate Elasticsearch with data:

```bash
python scripts/run_etl.py
```

This will:
- Download GADM administrative boundaries
- Extract hotel and landmark data from OpenStreetMap
- Transform and load data into Elasticsearch

**Note**: This process may take several hours depending on your internet connection and system performance.

### 2. Start the API Server

Once the ETL pipeline is complete, start the API server:

```bash
python scripts/run_api.py
```

The API will be available at:
- Main API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- OpenAPI spec: http://localhost:8000/openapi.json

## Development Setup

### 1. Install Development Dependencies

```bash
pip install -r requirements.txt
pip install pytest pytest-asyncio httpx
```

### 2. Run Tests

```bash
pytest tests/
```

### 3. Code Structure

```
src/
├── api/           # FastAPI application
├── etl/           # ETL pipeline
├── config/        # Configuration
└── common/        # Shared utilities
```

## Docker Setup (Optional)

### 1. Build Docker Image

```bash
docker build -t etl-api .
```

### 2. Run with Docker Compose

```bash
docker-compose up -d
```

## Troubleshooting

### Common Issues

1. **Elasticsearch Connection Error**
   - Ensure Elasticsearch is running on the configured host and port
   - Check firewall settings
   - Verify Elasticsearch version compatibility

2. **Overpass API Timeout**
   - Increase `OVERPASS_TIMEOUT` in `.env`
   - Check internet connection
   - Consider using a different Overpass server

3. **Memory Issues**
   - Increase system memory
   - Process data in smaller chunks
   - Use streaming for large datasets

4. **Permission Errors**
   - Ensure write permissions for logs directory
   - Check file system permissions

### Logs

Check logs for detailed error information:

```bash
tail -f logs/etl_pipeline.log
```

### Health Checks

Test API health:

```bash
curl http://localhost:8000/
```

Test Elasticsearch connection:

```bash
curl http://localhost:9200/_cluster/health
```

## Production Deployment

### 1. Environment Configuration

For production, update `.env` with production values:

```bash
ELASTICSEARCH_HOST=your-elasticsearch-host:9200
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=WARNING
```

### 2. Process Management

Use a process manager like systemd or supervisor:

```ini
[program:etl-api]
command=/path/to/venv/bin/python scripts/run_api.py
directory=/path/to/modularized_etl_old_archive
user=www-data
autostart=true
autorestart=true
```

### 3. Reverse Proxy

Configure nginx or Apache as a reverse proxy:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Monitoring

### 1. Application Metrics

Monitor API performance:
- Response times
- Error rates
- Request volume

### 2. ETL Pipeline Monitoring

Monitor ETL pipeline:
- Processing times
- Data quality metrics
- Error rates

### 3. Elasticsearch Monitoring

Monitor Elasticsearch:
- Cluster health
- Index performance
- Disk usage 
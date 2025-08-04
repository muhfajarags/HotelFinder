![Project Cover](cover.png)

# 🏨 HotelFinder: Modular ETL & FastAPI for Indonesian Tourism 
[Demo Video](https://youtu.be/nGaKYxxIezs)

**HotelFinder** is a modular, full-stack solution for processing and exploring tourism data across Indonesia. With an advanced ETL pipeline, blazing-fast search via Elasticsearch, and a sleek frontend, HotelFinder makes tourism data accessible, searchable, and actionable.

---

## 🌍 Overview

HotelFinder enables:

* ✈️ **Automated Data Extraction**: Pulling tourism-related data from OpenStreetMap (via Overpass API)
* ⚖️ **Smart Data Processing**: Using GADM regional boundaries
* 💾 **Searchable Storage**: Elasticsearch-backed search infrastructure
* 🚀 **FastAPI REST API**: Serving hotel, landmark, and regional data
* 🗺️ **Interactive Frontend Demo**: Responsive, modern UI with real-time autocomplete

---

## 📁 Project Structure

```
├── src/
│   ├── api/              # FastAPI implementation
│   ├── etl/              # ETL pipeline modules
│   ├── config/           # Configuration management
│   └── common/           # Shared utilities
├── tests/                # Test suite
├── scripts/              # Utility scripts (e.g., run_etl.py)
├── docs/                 # Documentation
├── logs/                 # Log files
├── index.html            # Frontend demo
└── docker-compose.yml    # Dockerized services
```

---

## 🌐 Key Features

### 🧰 ETL Pipeline

* Extracts Indonesian tourism data via Overpass API
* Processes GADM level 4 regional boundaries
* Validates & transforms geospatial data
* Loads data into Elasticsearch indexes

### 💾 RESTful API (FastAPI)

* `/autocomplete` — Instant search suggestions
* `/hotelsearch` — Precise hotel matching
* `/landmarksearch` — Nearby hotels to landmarks
* `/regionsearch` — Region-based hotel listings

### 🔍 Frontend Preview (index.html)

* Autocomplete-powered search input
* Category display: Hotels, Landmarks, Regions
* Fully responsive layout
* Stylish cards and transitions

---

## ⚙️ Getting Started

### 1. Clone the Repo

```bash
git clone <repository-url>
cd modularized_etl_old_archive
```

### 2. Configure Environment

```bash
cp env.example .env
# Customize your .env
```

### 3. Start Dockerized Services

```bash
docker-compose up -d
# Monitor status with: docker-compose ps
```

### 4. Run the ETL Pipeline

```bash
python scripts/run_etl.py
```

### 5. Launch the API

```bash
python scripts/run_api.py
```

---

## 🌐 Try the Frontend

1. Open `index.html` directly or serve it:

```bash
python -m http.server 8080
# Visit: http://localhost:8080
```

2. Example Queries:

* `Bali` → Regions & Landmarks
* `Tanah Lot` → Landmark Search
* `Grand Hyatt` → Hotel Search

---

## 🔢 API Documentation

Available after API launch:

* Swagger: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🪧 Docker Services

* **Elasticsearch 8.11.0**

  * Ports: `9200`, `9300`
  * Dev-mode configuration

* **Kibana 8.11.0**

  * Port: `6001`
  * Connects to Elasticsearch automatically

### Helpful Docker Commands

```bash
docker-compose logs -f
docker-compose down
docker-compose down -v
```

---

## 📊 Developer Notes

### 🔧 Testing

```bash
pytest tests/
```

### 🔢 .env Variables

* `ELASTICSEARCH_HOST`
* `ELASTICSEARCH_PORT`
* `API_HOST`, `API_PORT`
* `LOG_LEVEL`

### 💡 Common Issues

* **Elastic errors** → Check logs & service status
* **CORS/API issues** → Confirm API runs on `http://localhost:8000`
* **Port conflicts** → Free up 9200, 9300, 6001

---

## ✉️ License

MIT License. Open for modification and distribution.

---

Crafted with ❤️ for Indonesian tourism developers.

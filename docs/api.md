# API Documentation

## Overview

The Bali Tourism Data API provides endpoints for searching hotels, landmarks, and regions in Bali and Indonesia.

## Base URL

```
http://localhost:8000
```

## Endpoints

### 1. Autocomplete

**Endpoint:** `GET /autocomplete`

**Description:** Returns search suggestions for hotels, landmarks, and regions.

**Query Parameters:**
- `q` (required): Search query string (minimum 1 character)

**Response:**
```json
{
  "regions": [
    {
      "desa": "Kuta",
      "kecamatan": "Kuta",
      "kab_kota": "Badung",
      "provinsi": "Bali",
      "hotel_count": 150
    }
  ],
  "landmarks": [
    {
      "name": "Kuta Beach",
      "leisure": "Beach",
      "hotel_count": 25
    }
  ],
  "hotels": [
    {
      "name": "Kuta Beach Hotel",
      "tourism": "hotel"
    }
  ]
}
```

### 2. Hotel Search

**Endpoint:** `GET /hotelsearch`

**Description:** Search for exact hotel match by name.

**Query Parameters:**
- `q` (required): Exact hotel name search query

**Response:**
```json
{
  "hotel": {
    "name": "Kuta Beach Hotel",
    "tourism": "hotel",
    "location": "-8.7261,115.1804"
  }
}
```

### 3. Landmark Search

**Endpoint:** `GET /landmarksearch`

**Description:** Search for exact landmark match and return nearby hotels within 10km.

**Query Parameters:**
- `q` (required): Exact landmark name search query

**Response:**
```json
{
  "landmark": {
    "name": "Kuta Beach",
    "leisure": "Beach",
    "location": "-8.7261,115.1804",
    "hotel_count_within_10km": 25
  },
  "hotels": [
    {
      "name": "Kuta Beach Hotel",
      "tourism": "hotel"
    }
  ]
}
```

### 4. Region Search

**Endpoint:** `GET /regionsearch`

**Description:** Search for exact region match and return hotels in that region.

**Query Parameters:**
- `q` (required): Exact region name search query (desa, kecamatan, or kab_kota)

**Response:**
```json
{
  "region": {
    "desa": "Kuta",
    "kecamatan": "Kuta",
    "kab_kota": "Badung",
    "provinsi": "Bali",
    "hotel_count": 150
  },
  "hotels": [
    {
      "name": "Kuta Beach Hotel",
      "tourism": "hotel"
    }
  ]
}
```

## Error Responses

### 404 Not Found
```json
{
  "detail": "Hotel not found"
}
```

### 503 Service Unavailable
```json
{
  "detail": "Elasticsearch service unavailable"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error: [error message]"
}
```

## Usage Examples

### Search for hotels in Kuta
```bash
curl "http://localhost:8000/autocomplete?q=kuta"
```

### Find a specific hotel
```bash
curl "http://localhost:8000/hotelsearch?q=Kuta Beach Hotel"
```

### Find landmarks near Kuta Beach
```bash
curl "http://localhost:8000/landmarksearch?q=Kuta Beach"
```

### Find hotels in Kuta region
```bash
curl "http://localhost:8000/regionsearch?q=Kuta"
``` 
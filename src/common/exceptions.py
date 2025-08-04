"""Custom exceptions for the ETL and API project."""


class ETLException(Exception):
    """Base exception for ETL pipeline errors."""
    pass


class ExtractionError(ETLException):
    """Raised when data extraction fails."""
    pass


class TransformationError(ETLException):
    """Raised when data transformation fails."""
    pass


class LoadingError(ETLException):
    """Raised when data loading fails."""
    pass


class ElasticsearchConnectionError(ETLException):
    """Raised when Elasticsearch connection fails."""
    pass


class OverpassAPIError(ETLException):
    """Raised when Overpass API requests fail."""
    pass


class GeometryValidationError(ETLException):
    """Raised when geometry validation fails."""
    pass


class APIException(Exception):
    """Base exception for API errors."""
    pass


class SearchError(APIException):
    """Raised when search operations fail."""
    pass 
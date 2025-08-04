"""Tests for autocomplete API endpoint."""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_autocomplete_endpoint():
    """Test autocomplete endpoint."""
    # TODO: Implement autocomplete tests
    response = client.get("/autocomplete?q=kuta")
    assert response.status_code == 200


def test_autocomplete_empty_query():
    """Test autocomplete with empty query."""
    # TODO: Implement test for empty query
    pass


def test_autocomplete_no_results():
    """Test autocomplete with no results."""
    # TODO: Implement test for no results
    pass 
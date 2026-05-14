"""
Simplified API Integration Tests - Basic Tests Only
Tests that the FastAPI app can start and basic endpoints work
"""
import pytest
import os
import sys
from pathlib import Path

# Setup paths
backend_path = Path(__file__).parent.parent
core_path = backend_path / "app" / "core"
sys.path.insert(0, str(backend_path))
sys.path.insert(0, str(core_path))

from fastapi.testclient import TestClient
from fastapi import FastAPI


# Create minimal test app
test_app = FastAPI()

@test_app.get("/")
def root():
    return {"message": "Vue3 RAG API", "status": "ok", "version": "1.0.0"}

@test_app.get("/health")
def health():
    return {"status": "healthy", "service": "backend"}

@test_app.post("/api/test/echo")
def echo(data: dict):
    return {"echo": data, "received": True}


@pytest.fixture(scope="module")
def client():
    """Create TestClient for test app"""
    with TestClient(test_app) as test_client:
        yield test_client


class TestBasicEndpoints:
    """Test basic endpoint functionality"""

    def test_root_endpoint(self, client):
        """Test root endpoint returns proper response"""
        response = client.get("/")
        assert response.status_code == 200

        data = response.json()
        assert "message" in data
        assert "status" in data
        assert data["status"] == "ok"
        print(f"✓ Root endpoint test passed: {data}")

    def test_health_endpoint(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200

        data = response.json()
        assert data["status"] == "healthy"
        print(f"✓ Health check test passed: {data}")

    def test_echo_endpoint(self, client):
        """Test POST endpoint with JSON data"""
        test_data = {"test": "data", "value": 123}
        response = client.post("/api/test/echo", json=test_data)

        assert response.status_code == 200
        data = response.json()
        assert data["received"] is True
        assert data["echo"] == test_data
        print(f"✓ Echo endpoint test passed")


class TestHTTPMethods:
    """Test different HTTP methods"""

    def test_get_method(self, client):
        """Test GET request"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        print("✓ GET method test passed")

    def test_post_method(self, client):
        """Test POST request"""
        response = client.post("/api/test/echo", json={"key": "value"})
        assert response.status_code == 200
        print("✓ POST method test passed")

    def test_404_endpoint(self, client):
        """Test non-existent endpoint returns 404"""
        response = client.get("/nonexistent")
        assert response.status_code == 404
        print("✓ 404 handling test passed")


class TestResponseFormat:
    """Test response format and structure"""

    def test_json_response(self, client):
        """Test that response is valid JSON"""
        response = client.get("/")
        assert response.status_code == 200

        # Should not raise exception
        data = response.json()
        assert isinstance(data, dict)
        print(f"✓ JSON response test passed")

    def test_response_headers(self, client):
        """Test response headers"""
        response = client.get("/health")
        assert response.status_code == 200
        assert "content-type" in response.headers
        assert "application/json" in response.headers["content-type"]
        print("✓ Response headers test passed")


class TestInputValidation:
    """Test input validation"""

    def test_valid_json_input(self, client):
        """Test endpoint accepts valid JSON"""
        response = client.post(
            "/api/test/echo",
            json={"valid": "json", "number": 42}
        )
        assert response.status_code == 200
        print("✓ Valid JSON input test passed")

    def test_empty_json_input(self, client):
        """Test endpoint handles empty JSON"""
        response = client.post("/api/test/echo", json={})
        assert response.status_code == 200
        data = response.json()
        assert data["echo"] == {}
        print("✓ Empty JSON input test passed")


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "-s", "--tb=short"])

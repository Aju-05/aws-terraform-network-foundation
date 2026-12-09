import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from main import app

def test_root_endpoint():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.get_json()["service"] == "cloud-ops-demo"

def test_health_endpoint():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}

def test_status_endpoint():
    response = app.test_client().get("/api/v1/status")
    body = response.get_json()
    assert response.status_code == 200
    assert body["status"] == "running"
    assert body["version"] == "1.0.0"

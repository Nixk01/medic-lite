from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_endpoints(client):
    expected = {"service": "medic-lite", "version": "0.1.0", "status": "operational"}
    assert client.get("/").json() == expected
    assert client.get("/api/v1/status").json() == expected
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").json() == {"status": "ready"}
    assert client.get("/docs").status_code == 200


def test_readiness_lifespan():
    app = create_app(Settings(_env_file=None))
    client = TestClient(app)
    assert client.get("/health/ready").status_code == 503
    with client:
        assert client.get("/health/ready").status_code == 200
    assert client.get("/health/ready").status_code == 503


def test_production_docs():
    with TestClient(create_app(Settings(_env_file=None, app_env="production"))) as client:
        for path in ("/docs", "/redoc", "/openapi.json"):
            assert client.get(path).status_code == 404

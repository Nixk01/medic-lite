def test_metrics(client):
    client.get("/api/v1/status")
    client.get("/arbitrary-secret")
    client.get("/different-secret")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/plain")
    assert (
        'medic_lite_http_requests_total{method="GET",route="/api/v1/status",status_code="200"} 1.0'
        in response.text
    )
    assert (
        'medic_lite_http_requests_total{method="GET",route="unmatched",status_code="404"} 2.0'
        in response.text
    )
    assert "medic_lite_http_request_duration_seconds_bucket" in response.text
    assert "arbitrary-secret" not in response.text
    assert 'route="/metrics"' not in client.get("/metrics").text


def test_registry_isolation(client):
    from fastapi.testclient import TestClient

    from app.main import create_app

    client.get("/")
    with TestClient(create_app()) as other:
        assert 'route="/"' not in other.get("/metrics").text

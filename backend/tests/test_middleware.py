import json
from uuid import UUID, uuid4

from app.core.logging import JsonFormatter


def test_request_id(client):
    supplied = str(uuid4())
    assert client.get("/", headers={"X-Request-ID": supplied}).headers["X-Request-ID"] == supplied
    generated = client.get("/", headers={"X-Request-ID": "invalid"}).headers["X-Request-ID"]
    assert str(UUID(generated)) == generated
    assert client.get("/").headers["X-Request-ID"] != generated


def test_cors(client):
    origin = "http://localhost:5173"
    response = client.get("/unknown", headers={"Origin": origin})
    assert response.headers["access-control-allow-origin"] == origin
    assert response.headers["access-control-expose-headers"] == "X-Request-ID"
    assert (
        "access-control-allow-origin"
        not in client.get("/", headers={"Origin": "https://evil.example"}).headers
    )
    for candidate, status in [(origin, 200), ("https://evil.example", 400)]:
        response = client.options(
            "/",
            headers={
                "Origin": candidate,
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "X-Request-ID",
            },
        )
        assert response.status_code == status
        assert "X-Request-ID" in response.headers


def test_structured_logging(client, monkeypatch):
    import logging

    records = []
    logger = logging.getLogger("medic_lite")
    monkeypatch.setattr(logger, "handle", records.append)
    response = client.get("/unknown-secret?token=private", headers={"Authorization": "private"})
    payload = json.loads(JsonFormatter().format(records[-1]))
    assert payload["request_id"] == response.headers["X-Request-ID"]
    assert payload["status_code"] == 404
    assert payload["route"] == "unmatched"
    assert "private" not in str(payload)
    assert "unknown-secret" not in str(payload)


def test_concurrent_request_ids(client):
    from concurrent.futures import ThreadPoolExecutor

    ids = [str(uuid4()) for _ in range(12)]

    def request(request_id):
        response = client.get("/", headers={"X-Request-ID": request_id})
        return response.headers["X-Request-ID"]

    with ThreadPoolExecutor(max_workers=4) as pool:
        assert list(pool.map(request, ids)) == ids

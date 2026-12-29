import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


@pytest.mark.parametrize(
    ("method", "path", "status", "code"),
    [
        ("GET", "/missing", 404, "NOT_FOUND"),
        ("POST", "/", 405, "METHOD_NOT_ALLOWED"),
    ],
)
def test_http_errors(client, method, path, status, code):
    response = client.request(method, path)
    assert response.status_code == status
    assert response.json()["error"]["code"] == code
    assert response.json()["error"]["request_id"] == response.headers["X-Request-ID"]
    if status == 405:
        assert "GET" in response.headers["allow"]


def test_validation_and_internal_error():
    app = create_app(Settings(_env_file=None, app_env="test"))

    @app.get("/integer/{value}")
    async def integer(value: int):
        return value

    @app.get("/failure")
    async def failure():
        raise RuntimeError("sensitive internal value")

    with TestClient(app) as client:
        invalid = client.get("/integer/private")
        assert invalid.status_code == 422
        assert "private" not in invalid.text
        failure_response = client.get("/failure", headers={"Origin": "http://localhost:5173"})
        assert failure_response.status_code == 500
        assert failure_response.json()["error"]["code"] == "INTERNAL_SERVER_ERROR"
        assert failure_response.headers["access-control-allow-origin"] == "http://localhost:5173"
        assert (
            failure_response.json()["error"]["request_id"]
            == failure_response.headers["X-Request-ID"]
        )
        assert "sensitive" not in failure_response.text

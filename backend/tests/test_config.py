import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_defaults(monkeypatch):
    for key in ("APP_ENV", "LOG_LEVEL", "CORS_ALLOWED_ORIGINS"):
        monkeypatch.delenv(key, raising=False)
    settings = Settings(_env_file=None)
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"
    assert "http://localhost:5173" in settings.allowed_origins


def test_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("LOG_LEVEL", "WARNING")
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", '["https://example.com"]')
    settings = Settings(_env_file=None)
    assert settings.app_env == "production"
    assert settings.log_level == "WARNING"
    assert settings.allowed_origins == ["https://example.com"]


@pytest.mark.parametrize(
    "origin",
    [
        "*",
        "https://*.example.com",
        "https://example.com/path",
        "https://user:pass@example.com",
        "file://localhost",
        "https://example.com:99999",
        "https://example.com?x=1",
    ],
)
def test_invalid_origin(origin):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, cors_allowed_origins=[origin])


def test_production_defaults(monkeypatch):
    monkeypatch.delenv("CORS_ALLOWED_ORIGINS", raising=False)
    assert Settings(_env_file=None, app_env="production").allowed_origins == []


@pytest.mark.parametrize("kwargs", [{"app_env": "invalid"}, {"log_level": "invalid"}])
def test_invalid_config(kwargs):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, **kwargs)


def test_dotenv_precedence(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("APP_ENV=test\nLOG_LEVEL=DEBUG\nCORS_ALLOWED_ORIGINS=[]\n")
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("CORS_ALLOWED_ORIGINS", raising=False)
    monkeypatch.setenv("LOG_LEVEL", "ERROR")
    settings = Settings(_env_file=env_file)
    assert settings.app_env == "test"
    assert settings.log_level == "ERROR"
    assert settings.allowed_origins == []

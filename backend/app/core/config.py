from typing import Literal
from urllib.parse import urlsplit

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)

    app_env: Literal["development", "test", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    cors_allowed_origins: list[str] | None = None

    @field_validator("cors_allowed_origins")
    @classmethod
    def validate_origins(cls, origins: list[str] | None) -> list[str] | None:
        if origins is None:
            return None
        for origin in origins:
            try:
                parsed = urlsplit(origin)
                port = parsed.port
            except ValueError:
                raise ValueError("Invalid CORS origin") from None
            if (
                parsed.scheme not in {"http", "https"}
                or not parsed.hostname
                or parsed.username is not None
                or parsed.password is not None
                or parsed.path
                or parsed.query
                or parsed.fragment
                or "*" in origin
                or any(char.isspace() for char in origin)
                or origin != f"{parsed.scheme}://{parsed.netloc}"
                or (port is not None and port == 0)
            ):
                raise ValueError("Invalid CORS origin")
        return origins

    @property
    def allowed_origins(self) -> list[str]:
        if self.cors_allowed_origins is not None:
            return self.cors_allowed_origins
        if self.app_env == "production":
            return []
        return ["http://localhost:5173", "http://127.0.0.1:5173"]

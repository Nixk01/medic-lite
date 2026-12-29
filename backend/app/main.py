from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from starlette.exceptions import HTTPException
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import Response

from app.api.health import router as health_router
from app.api.v1.router import router as v1_router
from app.core.config import Settings
from app.core.exceptions import http_error, validation_error
from app.core.logging import configure_logging
from app.core.metrics import ApplicationMetrics
from app.core.middleware import ErrorMiddleware, RequestMiddleware
from app.models.responses import ServiceStatus


@asynccontextmanager
async def lifespan(application: FastAPI) -> AsyncIterator[None]:
    application.state.ready = True
    try:
        yield
    finally:
        application.state.ready = False


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    configure_logging(settings.log_level)
    docs_enabled = settings.app_env != "production"
    application = FastAPI(
        title="Medic Lite",
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/docs" if docs_enabled else None,
        redoc_url="/redoc" if docs_enabled else None,
        openapi_url="/openapi.json" if docs_enabled else None,
    )
    application.state.ready = False
    metrics = ApplicationMetrics()
    application.add_exception_handler(HTTPException, http_error)
    application.add_exception_handler(RequestValidationError, validation_error)
    application.include_router(health_router)
    application.include_router(v1_router)

    @application.get("/")
    async def root() -> ServiceStatus:
        return ServiceStatus()

    @application.get("/metrics", include_in_schema=False)
    async def metrics_endpoint() -> Response:
        return Response(generate_latest(metrics.registry), media_type=CONTENT_TYPE_LATEST)

    # CORS wraps application error responses, and request tracking wraps CORS.
    application.add_middleware(ErrorMiddleware)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_methods=["GET"],
        allow_headers=["Accept", "Content-Type", "X-Request-ID"],
        expose_headers=["X-Request-ID"],
        allow_credentials=False,
    )
    application.add_middleware(RequestMiddleware, metrics=metrics)
    return application


app = create_app()

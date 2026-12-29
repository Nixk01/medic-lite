from fastapi import APIRouter, HTTPException, Request

from app.models.responses import ErrorResponse, HealthStatus

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", response_model=HealthStatus)
async def live() -> HealthStatus:
    return HealthStatus(status="alive")


@router.get("/ready", response_model=HealthStatus, responses={503: {"model": ErrorResponse}})
async def ready(request: Request) -> HealthStatus:
    if not request.app.state.ready:
        raise HTTPException(status_code=503)
    return HealthStatus(status="ready")

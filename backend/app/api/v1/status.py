from fastapi import APIRouter

from app.models.responses import ServiceStatus

router = APIRouter(prefix="/api/v1", tags=["status"])


@router.get("/status")
async def status() -> ServiceStatus:
    return ServiceStatus()

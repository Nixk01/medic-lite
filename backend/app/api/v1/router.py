from fastapi import APIRouter

from app.api.v1.status import router as status_router

router = APIRouter()
router.include_router(status_router)

from pydantic import BaseModel


class ServiceStatus(BaseModel):
    service: str = "medic-lite"
    version: str = "0.1.0"
    status: str = "operational"


class HealthStatus(BaseModel):
    status: str


class ErrorDetail(BaseModel):
    code: str
    message: str
    request_id: str


class ErrorResponse(BaseModel):
    error: ErrorDetail

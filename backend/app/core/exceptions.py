from http import HTTPStatus

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.models.responses import ErrorDetail, ErrorResponse


def error_response(
    request_id: str, status: int, headers: dict[str, str] | None = None
) -> JSONResponse:
    try:
        http_status = HTTPStatus(status)
        code = http_status.name
        message = http_status.phrase
    except ValueError:
        code, message = "HTTP_ERROR", "Request failed"
    if status == 422:
        code, message = "VALIDATION_ERROR", "Request validation failed"
    if status == 500:
        message = "Internal server error"
    payload = ErrorResponse(error=ErrorDetail(code=code, message=message, request_id=request_id))
    return JSONResponse(payload.model_dump(), status_code=status, headers=headers)


async def http_error(request: Request, exc: HTTPException) -> JSONResponse:
    return error_response(request.state.request_id, exc.status_code, exc.headers)


async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    return error_response(request.state.request_id, 422)

from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from typing import Dict, Any
import logging

# Set up logger
logger = logging.getLogger(__name__)

async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """Handle HTTP exceptions globally."""
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "An error occurred",
            "details": [str(exc.detail)]
        }
    )

async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle validation exceptions."""
    logger.error(f"Validation Exception: {str(exc)}")

    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation error",
            "details": ["Invalid input data"]
        }
    )

async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle general exceptions."""
    logger.error(f"General Exception: {str(exc)}", exc_info=True)

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "details": ["An unexpected error occurred"]
        }
    )

# Error response format
def create_error_response(error_message: str, details: list = None) -> Dict[str, Any]:
    """Create standardized error response."""
    response = {"error": error_message}
    if details:
        response["details"] = details
    return response
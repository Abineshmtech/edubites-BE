from rest_framework.response import Response
from rest_framework import status


def success_response(message: str = "", data=None, status_code: int = status.HTTP_200_OK) -> Response:
    """Return a consistent success response format.

    The JSON structure is:
        {
            "success": True,
            "message": "...",
            "data": {...}
        }
    """
    return Response(
        {
            "success": True,
            "message": message,
            "data": data or {},
        },
        status=status_code,
    )


def error_response(message: str = "", errors=None, status_code: int = status.HTTP_400_BAD_REQUEST) -> Response:
    """Return a consistent error response format.

    The JSON structure is:
        {
            "success": False,
            "message": "...",
            "data": {...}      # optional details/validation errors
        }
    """
    return Response(
        {
            "success": False,
            "message": message,
            "data": errors or {},
        },
        status=status_code,
    )

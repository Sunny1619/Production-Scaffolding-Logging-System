"""
Health check views for monitoring application status.

This module provides a simple health check endpoint that returns
a JSON response with HTTP 200 OK status.
"""

from django.http import JsonResponse


def health_check(request):
    """
    Health check endpoint.

    Returns a JSON response with status 'ok' and HTTP 200.

    Args:
        request: The incoming HTTP request object.

    Returns:
        JsonResponse: A JSON response with {"status": "ok"}.
    """
    return JsonResponse({"status": "ok"}, status=200)

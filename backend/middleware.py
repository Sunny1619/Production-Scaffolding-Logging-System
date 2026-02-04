"""
Custom middleware for request logging.

This middleware intercepts every incoming HTTP request and logs its metadata
including METHOD, PATH, STATUS_CODE, EXECUTION_TIME_MS, and USER_AGENT.
"""

import logging
import time

logger = logging.getLogger("request_logger")


class RequestLoggingMiddleware:
    """
    Middleware to log all incoming HTTP requests with detailed metadata.

    Log Format: [TIMESTAMP] [METHOD] [PATH] [STATUS_CODE] [EXECUTION_TIME_MS] [USER_AGENT]
    """

    def __init__(self, get_response):
        """Initialize the middleware with the get_response callable."""
        self.get_response = get_response

    def __call__(self, request):
        """
        Process each request and log its metadata.

        Args:
            request: The incoming HTTP request object.

        Returns:
            The HTTP response object.
        """
        # Capture the start time
        start_time = time.time()

        # Get the response from the next middleware/view
        response = self.get_response(request)

        # Calculate execution time in milliseconds
        execution_time_ms = int((time.time() - start_time) * 1000)

        # Extract request metadata
        method = request.method
        path = request.path
        status_code = response.status_code
        user_agent = request.META.get("HTTP_USER_AGENT", "Unknown")

        # Log the request in the required format
        logger.info(
            "[%s] [%s] [%d] [%dms] [%s]",
            method,
            path,
            status_code,
            execution_time_ms,
            user_agent,
        )

        return response

"""Deskline CA Office Automation SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineCaOfficeAutomationClient, BoundCaOfficeAutomationConsumer, __version__
from .async_client import AsyncBoundCaOfficeAutomationConsumer, AsyncDesklineCaOfficeAutomationClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundCaOfficeAutomationConsumer",
    "AsyncDesklineCaOfficeAutomationClient",
    "BoundCaOfficeAutomationConsumer",
    "DesklineCaOfficeAutomationClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]

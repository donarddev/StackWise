from __future__ import annotations


class StackWiseError(Exception):
    """Base exception type for application-level failures."""


class DataAccessError(StackWiseError):
    """Raised when static data cannot be loaded or validated."""


class ValidationError(StackWiseError):
    """Raised when user input is invalid for processing."""


class ExternalServiceError(StackWiseError):
    """Raised when an external dependency fails, such as Ollama."""

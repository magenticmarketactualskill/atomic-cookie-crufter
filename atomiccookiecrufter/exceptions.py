"""Custom exceptions for atomiccookiecrufter."""


class AtomicCookieCrufterError(Exception):
    """Base exception for all atomiccookiecrufter errors."""
    pass


class ConfigurationError(AtomicCookieCrufterError):
    """Raised when there's an error with configuration files."""
    pass


class MirrorValidationError(AtomicCookieCrufterError):
    """Raised when mirror validation fails."""
    pass


class TemplateNotFoundError(AtomicCookieCrufterError):
    """Raised when a template is not found."""
    pass


class MirrorStructureError(AtomicCookieCrufterError):
    """Raised when mirror structure doesn't match repository."""
    pass

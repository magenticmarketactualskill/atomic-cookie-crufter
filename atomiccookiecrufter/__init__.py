"""
atomiccookiecrufter - Atomic template management for cookiecutter projects.

This package provides a novel approach to managing cookiecutter templates
with mirror-based metadata storage in .atomiccookiecrufter/ directory.
"""

__version__ = "0.1.0"
__author__ = "AtomicCookieCrufter Contributors"
__license__ = "MIT"

from atomiccookiecrufter.config import Config
from atomiccookiecrufter.mirror import MirrorManager
from atomiccookiecrufter.validator import Validator
from atomiccookiecrufter.exceptions import (
    AtomicCookieCrufterError,
    ConfigurationError,
    MirrorValidationError,
    TemplateNotFoundError,
)

__all__ = [
    "__version__",
    "Config",
    "MirrorManager",
    "Validator",
    "AtomicCookieCrufterError",
    "ConfigurationError",
    "MirrorValidationError",
    "TemplateNotFoundError",
]

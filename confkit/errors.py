"""Exception types for confkit."""


class ConfkitError(Exception):
    """Base class for all confkit errors."""


class ParseError(ConfkitError):
    """Raised when input cannot be parsed."""


class ValidationError(ConfkitError):
    """Raised when a config fails schema validation."""

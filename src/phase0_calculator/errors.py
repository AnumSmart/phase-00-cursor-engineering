"""Domain and input errors. CLI maps these to stderr + exit code 2."""


class CalculatorError(Exception):
    """Recoverable calculator failure with a user-facing message."""

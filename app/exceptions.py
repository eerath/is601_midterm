# ~ Exceptions ~

class CalculatorError(Exception):
    pass # pragma: no cover

class ValidationError(CalculatorError):
    pass # pragma: no cover

class OperationError(CalculatorError):
    pass # pragma: no cover

class ConfigurationError(CalculatorError):
    pass # pragma: no cover
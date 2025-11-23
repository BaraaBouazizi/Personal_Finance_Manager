class FinanceError(Exception):
    """Base class for finance-related errors."""
    pass

class ValidationError(FinanceError):
    """Raised when data validation fails."""
    pass

class NotFoundError(FinanceError):
    """Raised when an item is not found."""
    pass

class StorageError(FinanceError):
    """Raised for errors related to CSV storage."""
    pass

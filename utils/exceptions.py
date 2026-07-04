class JobDashException(Exception):
    """Base exception for our application."""
    pass

class DatabaseError(JobDashException):
    """Raised when database operations fail."""
    pass

class ScrapingError(JobDashException):
    """Raised when web scraping fails."""
    pass

class APIError(JobDashException):
    """Raised when the job API is unreachable."""
    pass

class AuthError(JobDashException):
    """Raised for login or permission issues."""
    pass
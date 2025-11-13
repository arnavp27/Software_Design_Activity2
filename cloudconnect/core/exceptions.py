# ============================================================================
# FILE: core/exceptions.py
# ============================================================================
class ResourceException(Exception):
    """Base exception for resource errors"""
    pass

class ResourceNotFoundError(ResourceException):
    """Resource doesn't exist"""
    pass

class InvalidStateTransitionError(ResourceException):
    """Invalid state transition"""
    pass

class InvalidConfigError(ResourceException):
    """Configuration validation failed"""
    pass

class ResourceAlreadyExistsError(ResourceException):
    """Resource already exists"""
    pass
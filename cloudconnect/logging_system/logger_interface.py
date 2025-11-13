
# ============================================================================
# FILE: logging_system/logger_interface.py
# ============================================================================
from abc import ABC, abstractmethod

class ILogger(ABC):
    """Logger interface"""
    
    @abstractmethod
    def log(self, message):
        pass
# ============================================================================
# FILE: logging_system/console_logger.py
# ============================================================================
from logging_system.logger_interface import ILogger

class ConsoleLogger(ILogger):
    """Log to console"""
    
    def log(self, message):
        print(message)
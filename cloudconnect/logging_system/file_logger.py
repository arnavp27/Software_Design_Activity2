# ============================================================================
# FILE: logging_system/file_logger.py
# ============================================================================
import os
from logging_system.logger_interface import ILogger

class FileLogger(ILogger):
    """Log to file"""
    
    def __init__(self, logs_dir="./logs"):
        self.logs_dir = logs_dir
        os.makedirs(self.logs_dir, exist_ok=True)
    
    def log(self, message):
        """Write to log file based on resource type"""
        resource_type = self._extract_type(message)
        log_file = os.path.join(self.logs_dir, f"{resource_type.lower()}.log")
        
        with open(log_file, "a") as f:
            f.write(message + "\n")
    
    def _extract_type(self, message):
        """Extract resource type from message"""
        # Format: [TIME] ResourceType Name action...
        parts = message.split()
        if len(parts) >= 2:
            return parts[1]
        return "system"
    
    def read_logs(self, resource_type=None, count=50):
        """Read last N log lines"""
        if resource_type:
            log_file = os.path.join(self.logs_dir, f"{resource_type.lower()}.log")
            if os.path.exists(log_file):
                with open(log_file, "r") as f:
                    lines = f.readlines()
                    return lines[-count:] if lines else []
        return []
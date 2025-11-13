# ============================================================================
# FILE: logging_system/resource_logger.py
# ============================================================================
from datetime import datetime

class ResourceLogger:
    """Decorator - wraps resource and adds logging"""
    
    def __init__(self, resource, loggers):
        self.resource = resource
        self.loggers = loggers
        # Log creation immediately when wrapping
        self._log_action("created")
    
    def start(self):
        """Start and log"""
        self.resource.start()
        self._log_action("started")
    
    def stop(self):
        """Stop and log"""
        self.resource.stop()
        self._log_action("stopped")
    
    def delete(self):
        """Delete and log"""
        self.resource.delete()
        self._log_action("deleted")
    
    def get_name(self):
        return self.resource.get_name()
    
    def get_state(self):
        return self.resource.get_state()
    
    def get_config(self):
        return self.resource.get_config()
    
    def get_info(self):
        return self.resource.get_info()
    
    def _log_action(self, action):
        """Format and log to all loggers"""
        message = self._format_message(action)
        for logger in self.loggers:
            logger.log(message)
    
    def _format_message(self, action):
        """Format: [HH:MM AM/PM] ResourceType Name action in location"""
        time_str = datetime.now().strftime("%I:%M %p")
        resource_type = self.resource.__class__.__name__
        name = self.get_name()
        
        # Get location if available
        config = self.get_config()
        location = ""
        if hasattr(config, 'region'):
            location = config.region
        
        # Build message
        message = f"[{time_str}] {resource_type} {name} {action}"
        if location:
            message += f" in {location}"
        
        return message
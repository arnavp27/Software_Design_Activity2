# ============================================================================
# FILE: factory/factory.py
# ============================================================================
from factory.registry import ResourceRegistry
from core.exceptions import InvalidConfigError, ResourceAlreadyExistsError

class ResourceFactory:
    """Factory for creating resources"""
    
    def __init__(self, registry):
        self.registry = registry
    
    def create_resource(self, type_name, name, config_dict):
        """Create resource instance"""
        resource_class = self.registry.get_resource_class(type_name)
        config_class = self.registry.get_config_class(type_name)
        
        config = config_class(**config_dict)
        config.validate()
        
        resource = resource_class(name, config)
        return resource
    
    def get_available_types(self):
        """Get list of available types"""
        return self.registry.list_types()
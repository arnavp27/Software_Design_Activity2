# ============================================================================
# FILE: factory/registry.py
# ============================================================================
from core.exceptions import ResourceNotFoundError

class ResourceRegistry:
    """Static registry for resource type mapping"""
    
    _registry = {}
    _config_registry = {}
    
    @staticmethod
    def register(type_name, resource_class, config_class):
        """Register resource type"""
        ResourceRegistry._registry[type_name] = resource_class
        ResourceRegistry._config_registry[type_name] = config_class
    
    @staticmethod
    def get_resource_class(type_name):
        """Get resource class by type name"""
        if type_name not in ResourceRegistry._registry:
            raise ResourceNotFoundError(f"Unknown resource type: {type_name}")
        return ResourceRegistry._registry[type_name]
    
    @staticmethod
    def get_config_class(type_name):
        """Get config class by type name"""
        if type_name not in ResourceRegistry._config_registry:
            raise ResourceNotFoundError(f"Unknown config type: {type_name}")
        return ResourceRegistry._config_registry[type_name]
    
    @staticmethod
    def list_types():
        """List all registered types"""
        return list(ResourceRegistry._registry.keys())

# ============================================================================
# FILE: data/storage_manager.py
# ============================================================================
from core.exceptions import ResourceNotFoundError, ResourceAlreadyExistsError

class StorageManager:
    """In-memory resource storage"""
    
    def __init__(self):
        self.resources = {}
    
    def save(self, resource):
        """Save resource"""
        name = resource.get_name()
        if name in self.resources:
            raise ResourceAlreadyExistsError(f"Resource {name} already exists")
        self.resources[name] = resource
    
    def get(self, name):
        """Get resource by name"""
        if name not in self.resources:
            raise ResourceNotFoundError(f"Resource {name} not found")
        return self.resources[name]
    
    def get_all(self):
        """Get all resources"""
        return list(self.resources.values())
    
    def get_by_type(self, resource_type):
        """Get resources of specific type"""
        return [r for r in self.resources.values()
                if r.get_info()["type"] == resource_type]
    
    def exists(self, name):
        """Check if resource exists"""
        return name in self.resources
# ============================================================================
# FILE: core/resource.py
# ============================================================================
from abc import ABC, abstractmethod
from datetime import datetime
from core.state import ResourceState, VALID_TRANSITIONS
from core.exceptions import InvalidStateTransitionError


class Resource(ABC):
    """Abstract base for all resources"""
    
    def __init__(self, name, config):
        self.name = name
        self.config = config
        self.state = ResourceState.Created
        self.created_at = datetime.now()
    
    def can_transition(self, to_state):
        """Check if transition is valid"""
        return to_state in VALID_TRANSITIONS[self.state]
    
    def start(self):
        """Transition to Started"""
        if not self.can_transition(ResourceState.Started):
            raise InvalidStateTransitionError("Cannot start resource; must be in Created or Stopped state")
        self.state = ResourceState.Started
    
    def stop(self):
        """Transition to Stopped"""
        if not self.can_transition(ResourceState.Stopped):
            raise InvalidStateTransitionError("Cannot stop resource; must be in Started state")
        self.state = ResourceState.Stopped
    
    def delete(self):
        """Transition to Deleted"""
        if not self.can_transition(ResourceState.Deleted):
            raise InvalidStateTransitionError("Cannot delete running resource; must stop first")
        self.state = ResourceState.Deleted
    
    def get_name(self):
        return self.name
    
    def get_state(self):
        return self.state
    
    def get_config(self):
        return self.config
    
    def get_info(self):
        return {
            "name": self.name,
            "type": self.__class__.__name__,
            "state": self.state.value,
            "config": self.config.to_dict()
        }


class AppService(Resource):
    """AppService resource"""
    pass


class StorageAccount(Resource):
    """StorageAccount resource"""
    pass


class CacheDB(Resource):
    """CacheDB resource"""
    pass
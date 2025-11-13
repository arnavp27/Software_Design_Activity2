# ============================================================================
# FILE: core/state.py
# ============================================================================
from enum import Enum

class ResourceState(Enum):
    """Resource lifecycle states"""
    Created = "created"
    Started = "started"
    Stopped = "stopped"
    Deleted = "deleted"

VALID_TRANSITIONS = {
    ResourceState.Created: [ResourceState.Started, ResourceState.Deleted],
    ResourceState.Started: [ResourceState.Stopped],
    ResourceState.Stopped: [ResourceState.Started, ResourceState.Deleted],
    ResourceState.Deleted: []
}
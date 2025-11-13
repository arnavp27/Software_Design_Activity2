# ============================================================================
# FILE: core/config.py
# ============================================================================
from abc import ABC, abstractmethod
from core.exceptions import InvalidConfigError

VALID_RUNTIMES = {"python", "nodejs", "dotnet"}
VALID_REGIONS = {"EastUS", "WestEurope", "CentralIndia"}
VALID_REPLICA_COUNTS = list(range(1, 11))

VALID_ENCRYPTION = {True, False}
VALID_STORAGE_SIZE_RANGE = (10, 5000)

VALID_TTL_RANGE = (1, 86400)
VALID_CACHE_CAPACITY_RANGE = (64, 102400)
VALID_EVICTION_POLICIES = {"LRU", "FIFO", "LIFO"}


class ResourceConfig(ABC):
    """Abstract base for all configs"""
    
    @abstractmethod
    def validate(self):
        pass
    
    @abstractmethod
    def to_dict(self):
        pass


class AppServiceConfig(ResourceConfig):
    """AppService configuration"""
    
    def __init__(self, runtime, region, replica_count):
        self.runtime = runtime
        self.region = region
        self.replica_count = replica_count
    
    def validate(self):
        if self.runtime not in VALID_RUNTIMES:
            raise InvalidConfigError(f"Invalid runtime: {self.runtime}")
        if self.region not in VALID_REGIONS:
            raise InvalidConfigError(f"Invalid region: {self.region}")
        if self.replica_count not in VALID_REPLICA_COUNTS:
            raise InvalidConfigError(f"Replicas must be 1-10")
        return True
    
    def to_dict(self):
        return {
            "runtime": self.runtime,
            "region": self.region,
            "replica_count": self.replica_count
        }


class StorageAccountConfig(ResourceConfig):
    """StorageAccount configuration"""
    
    def __init__(self, encryption_enabled, access_key, max_size_gb):
        self.encryption_enabled = encryption_enabled
        self.access_key = access_key
        self.max_size_gb = max_size_gb
    
    def validate(self):
        if self.encryption_enabled not in VALID_ENCRYPTION:
            raise InvalidConfigError("Encryption must be True or False")
        if not self.access_key or len(self.access_key) == 0:
            raise InvalidConfigError("Access key cannot be empty")
        if not (VALID_STORAGE_SIZE_RANGE[0] <= self.max_size_gb <= VALID_STORAGE_SIZE_RANGE[1]):
            raise InvalidConfigError(f"Max size must be {VALID_STORAGE_SIZE_RANGE[0]}-{VALID_STORAGE_SIZE_RANGE[1]} GB")
        return True
    
    def to_dict(self):
        return {
            "encryption_enabled": self.encryption_enabled,
            "access_key": self.access_key,
            "max_size_gb": self.max_size_gb
        }


class CacheDBConfig(ResourceConfig):
    """CacheDB configuration"""
    
    def __init__(self, ttl_seconds, capacity_mb, eviction_policy):
        self.ttl_seconds = ttl_seconds
        self.capacity_mb = capacity_mb
        self.eviction_policy = eviction_policy
    
    def validate(self):
        if not (VALID_TTL_RANGE[0] <= self.ttl_seconds <= VALID_TTL_RANGE[1]):
            raise InvalidConfigError(f"TTL must be {VALID_TTL_RANGE[0]}-{VALID_TTL_RANGE[1]} seconds")
        if not (VALID_CACHE_CAPACITY_RANGE[0] <= self.capacity_mb <= VALID_CACHE_CAPACITY_RANGE[1]):
            raise InvalidConfigError(f"Capacity must be {VALID_CACHE_CAPACITY_RANGE[0]}-{VALID_CACHE_CAPACITY_RANGE[1]} MB")
        if self.eviction_policy not in VALID_EVICTION_POLICIES:
            raise InvalidConfigError(f"Eviction policy must be one of {VALID_EVICTION_POLICIES}")
        return True
    
    def to_dict(self):
        return {
            "ttl_seconds": self.ttl_seconds,
            "capacity_mb": self.capacity_mb,
            "eviction_policy": self.eviction_policy
        }



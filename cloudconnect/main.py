
# ============================================================================
# FILE: main.py
# ============================================================================
import tkinter as tk
from core.resource import AppService, StorageAccount, CacheDB
from core.config import AppServiceConfig, StorageAccountConfig, CacheDBConfig
from factory.registry import ResourceRegistry
from factory.factory import ResourceFactory
from logging_system.console_logger import ConsoleLogger
from logging_system.file_logger import FileLogger
from data.storage_manager import StorageManager
from ui.gui import CloudConsole


def initialize():
    """Initialize application"""
    # Register resource types
    ResourceRegistry.register("AppService", AppService, AppServiceConfig)
    ResourceRegistry.register("StorageAccount", StorageAccount, StorageAccountConfig)
    ResourceRegistry.register("CacheDB", CacheDB, CacheDBConfig)
    
    # Create factory and storage
    factory = ResourceFactory(ResourceRegistry)
    storage = StorageManager()
    
    # Create loggers
    console_logger = ConsoleLogger()
    file_logger = FileLogger("./logs")
    loggers = [console_logger, file_logger]
    
    return factory, storage, loggers


def main():
    """Main entry point"""
    factory, storage, loggers = initialize()
    
    root = tk.Tk()
    gui = CloudConsole(root, factory, storage, loggers)
    root.mainloop()


if __name__ == "__main__":
    main()
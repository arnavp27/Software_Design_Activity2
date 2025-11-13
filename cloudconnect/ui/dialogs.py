import tkinter as tk
from tkinter import ttk, messagebox
from core.config import (
    VALID_RUNTIMES, VALID_REGIONS, VALID_REPLICA_COUNTS,
    VALID_EVICTION_POLICIES
)
from logging_system.resource_logger import ResourceLogger

class CreateResourceDialog:
    """Dialog to create resource"""
    
    def __init__(self, parent, factory, storage, loggers):
        self.factory = factory
        self.storage = storage
        self.loggers = loggers
        
        self.top = tk.Toplevel(parent)
        self.top.title("Create Resource")
        self.top.geometry("400x400")
        
        self.resource_type = tk.StringVar()
        self.name_var = tk.StringVar()
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup dialog UI"""
        # Type selection
        ttk.Label(self.top, text="Type:").pack(pady=5)
        type_frame = ttk.Frame(self.top)
        type_frame.pack()
        for rtype in self.factory.get_available_types():
            ttk.Radiobutton(type_frame, text=rtype, variable=self.resource_type, 
                          value=rtype, command=self._on_type_changed).pack(anchor=tk.W)
        
        # Name
        ttk.Label(self.top, text="Name:").pack(pady=5)
        ttk.Entry(self.top, textvariable=self.name_var).pack()
        
        # Config frame
        self.config_frame = ttk.Frame(self.top)
        self.config_frame.pack(pady=10)
        
        self.config_vars = {}
        
        # Buttons
        btn_frame = ttk.Frame(self.top)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Create", command=self._on_create).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=self.top.destroy).pack(side=tk.LEFT, padx=5)
    
    def _on_type_changed(self):
        """Update config fields based on type"""
        for widget in self.config_frame.winfo_children():
            widget.destroy()
        self.config_vars = {}
        
        rtype = self.resource_type.get()
        if rtype == "AppService":
            self._add_field("runtime", "Runtime", VALID_RUNTIMES)
            self._add_field("region", "Region", VALID_REGIONS)
            self._add_field("replica_count", "Replicas", VALID_REPLICA_COUNTS)
        elif rtype == "StorageAccount":
            self._add_field("encryption_enabled", "Encryption", [True, False])
            self._add_text_field("access_key", "Access Key")
            self._add_field("max_size_gb", "Max Size (GB)", [10, 50, 100, 500, 1000, 5000])
        elif rtype == "CacheDB":
            self._add_field("ttl_seconds", "TTL (seconds)", [60, 300, 900, 3600])
            self._add_field("capacity_mb", "Capacity (MB)", [64, 256, 512, 1024])
            self._add_field("eviction_policy", "Eviction Policy", VALID_EVICTION_POLICIES)
    
    def _add_field(self, key, label, options):
        """Add dropdown field"""
        ttk.Label(self.config_frame, text=f"{label}:").pack()
        var = tk.StringVar()
        self.config_vars[key] = var
        combo = ttk.Combobox(self.config_frame, textvariable=var, values=list(options), state="readonly")
        combo.pack()
    
    def _add_text_field(self, key, label):
        """Add text input field"""
        ttk.Label(self.config_frame, text=f"{label}:").pack()
        var = tk.StringVar()
        self.config_vars[key] = var
        ttk.Entry(self.config_frame, textvariable=var).pack()
    
    def _on_create(self):
        """Create resource"""
        if not self.resource_type.get():
            messagebox.showwarning("Warning", "Please select a type")
            return
        
        if not self.name_var.get():
            messagebox.showwarning("Warning", "Please enter a name")
            return
        
        try:
            # Build config dict
            config_dict = {}
            for key, var in self.config_vars.items():
                value = var.get()
                if key == "encryption_enabled":
                    config_dict[key] = value == "True"
                elif key in ["replica_count", "max_size_gb", "ttl_seconds", "capacity_mb"]:
                    config_dict[key] = int(value)
                else:
                    config_dict[key] = value
            
            # Validate all fields filled
            if not all(config_dict.values()):
                messagebox.showwarning("Warning", "Please fill all fields")
                return
            
            # Create resource
            resource = self.factory.create_resource(
                self.resource_type.get(),
                self.name_var.get(),
                config_dict
            )
            
            # Wrap with logger
            logged_resource = ResourceLogger(resource, self.loggers)
            
            # Save
            self.storage.save(logged_resource)
            
            messagebox.showinfo("Success", f"Created: {self.name_var.get()}")
            self.top.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e))


class ViewLogsDialog:
    """Dialog to view logs"""
    
    def __init__(self, parent, file_logger):
        self.file_logger = file_logger
        
        self.top = tk.Toplevel(parent)
        self.top.title("View Logs")
        self.top.geometry("600x400")
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup log viewer"""
        # Type selector frame
        type_frame = ttk.Frame(self.top)
        type_frame.pack(pady=5)
        
        ttk.Label(type_frame, text="Resource Type:").pack(side=tk.LEFT, padx=5)
        self.type_var = tk.StringVar(value="appservice")
        types = ["appservice", "storageaccount", "cachedb"]
        
        combo = ttk.Combobox(type_frame, textvariable=self.type_var, values=types, state="readonly", width=20)
        combo.pack(side=tk.LEFT, padx=5)
        
        # Bind to selection change (works in all Python versions)
        combo.bind("<<ComboboxSelected>>", lambda e: self._on_type_changed())
        
        # Refresh button
        ttk.Button(type_frame, text="Refresh", command=self._on_type_changed).pack(side=tk.LEFT, padx=5)
        
        # Text widget with scrollbar
        text_frame = ttk.Frame(self.top)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text = tk.Text(text_frame, yscrollcommand=scrollbar.set, wrap=tk.WORD, height=20)
        self.text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text.yview)
        
        self.text.config(state=tk.DISABLED)
        
        # Load initial logs
        self._on_type_changed()
    
    def _on_type_changed(self):
        """Load logs for selected type"""
        self.text.config(state=tk.NORMAL)
        self.text.delete(1.0, tk.END)
        
        if not self.file_logger:
            self.text.insert(tk.END, "No logger available")
            self.text.config(state=tk.DISABLED)
            return
        
        rtype = self.type_var.get()
        logs = self.file_logger.read_logs(rtype, count=100)
        
        if logs:
            for log in logs:
                self.text.insert(tk.END, log.strip() + "\n")
        else:
            self.text.insert(tk.END, f"No logs found for {rtype}")
        
        self.text.config(state=tk.DISABLED)

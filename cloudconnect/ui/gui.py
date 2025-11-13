# ============================================================================
# FILE: ui/gui.py
# ============================================================================
import tkinter as tk
from tkinter import ttk, messagebox
from ui.dialogs import CreateResourceDialog, ViewLogsDialog

class CloudConsole:
    """Main Tkinter GUI"""
    
    def __init__(self, root, factory, storage, loggers):
        self.root = root
        self.factory = factory
        self.storage = storage
        self.loggers = loggers
        self.file_logger = next((l for l in loggers if hasattr(l, 'read_logs')), None)
        
        self.root.title("CloudConnect - Cloud Resource Manager")
        self.root.geometry("900x600")
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup UI components"""
        # Button frame
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Create", command=self.on_create).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Start", command=self.on_start).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Stop", command=self.on_stop).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.on_delete).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="View Logs", command=self.on_view_logs).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Exit", command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
        # Table frame
        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Treeview
        columns = ("Name", "Type", "State", "Region/Size")
        self.tree = ttk.Treeview(table_frame, columns=columns, height=15)
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("Name", anchor=tk.W, width=150)
        self.tree.column("Type", anchor=tk.W, width=150)
        self.tree.column("State", anchor=tk.W, width=100)
        self.tree.column("Region/Size", anchor=tk.W, width=150)
        
        self.tree.heading("#0", text="", anchor=tk.W)
        self.tree.heading("Name", text="Name", anchor=tk.W)
        self.tree.heading("Type", text="Type", anchor=tk.W)
        self.tree.heading("State", text="State", anchor=tk.W)
        self.tree.heading("Region/Size", text="Region/Size", anchor=tk.W)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.refresh_display()
    
    def on_create(self):
        """Handle create button"""
        dialog = CreateResourceDialog(self.root, self.factory, self.storage, self.loggers)
        self.root.wait_window(dialog.top)
        self.refresh_display()
    
    def on_start(self):
        """Handle start button"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a resource")
            return
        
        item = selection[0]
        name = self.tree.item(item)["values"][0]
        
        try:
            resource = self.storage.get(name)
            resource.start()
            self.status_var.set(f"Started: {name}")
            self.refresh_display()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def on_stop(self):
        """Handle stop button"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a resource")
            return
        
        item = selection[0]
        name = self.tree.item(item)["values"][0]
        
        try:
            resource = self.storage.get(name)
            resource.stop()
            self.status_var.set(f"Stopped: {name}")
            self.refresh_display()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def on_delete(self):
        """Handle delete button"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a resource")
            return
        
        item = selection[0]
        name = self.tree.item(item)["values"][0]
        
        try:
            resource = self.storage.get(name)
            resource.delete()
            self.status_var.set(f"Deleted: {name}")
            self.refresh_display()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def on_view_logs(self):
        """Handle view logs button"""
        dialog = ViewLogsDialog(self.root, self.file_logger)
        self.root.wait_window(dialog.top)
    
    def refresh_display(self):
        """Refresh resource table"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for resource in self.storage.get_all():
            info = resource.get_info()
            config = info["config"]
            
            region_size = ""
            if "region" in config:
                region_size = config["region"]
            elif "max_size_gb" in config:
                region_size = f"{config['max_size_gb']} GB"
            
            self.tree.insert("", tk.END, values=(
                info["name"],
                info["type"],
                info["state"],
                region_size
            ))

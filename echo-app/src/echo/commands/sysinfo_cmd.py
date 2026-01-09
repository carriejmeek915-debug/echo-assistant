import platform
import os
import psutil

def get_system_info():
    """Retrieve system information including OS details and hardware specs."""
    system_info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.architecture()[0],
        "Processor": platform.processor(),
        "RAM": f"{round(psutil.virtual_memory().total / (1024 ** 3), 2)} GB",
        "CPU Cores": psutil.cpu_count(logical=False),
        "Logical CPUs": psutil.cpu_count(logical=True)
    }
    return system_info

def display_system_info():
    """Display the system information in a user-friendly format."""
    info = get_system_info()
    info_str = "\n".join([f"{key}: {value}" for key, value in info.items()])
    print("System Information:\n" + info_str)
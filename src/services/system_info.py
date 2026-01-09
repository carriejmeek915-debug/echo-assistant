def get_system_info():
    import platform
    import os

    system_info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.architecture(),
        "Processor": platform.processor(),
        "Machine": platform.machine(),
        "Node": platform.node(),
        "Release": platform.release(),
        "System": platform.system(),
        "Python Version": platform.python_version(),
        "Environment": os.environ
    }

    return system_info


def display_system_info():
    info = get_system_info()
    info_str = "\n".join(f"{key}: {value}" for key, value in info.items())
    return info_str
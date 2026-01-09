from datetime import datetime

def get_current_time():
    """Returns the current time as a formatted string."""
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

def time_command():
    """Handles the time command and returns the current time."""
    current_time = get_current_time()
    return f"The current time is: {current_time}"
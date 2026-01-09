def get_current_time():
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def format_time(time_string):
    return f"The current time is: {time_string}"
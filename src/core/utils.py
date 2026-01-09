def get_current_timestamp():
    from datetime import datetime
    return datetime.now().isoformat()

def format_message(message):
    return f"[Echo Assistant]: {message}"

def log_event(event):
    with open("event_log.txt", "a") as log_file:
        log_file.write(f"{get_current_timestamp()} - {event}\n")

def load_config(config_file):
    import json
    with open(config_file, "r") as file:
        return json.load(file)

def save_config(config_file, config_data):
    import json
    with open(config_file, "w") as file:
        json.dump(config_data, file, indent=4)
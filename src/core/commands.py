def get_time():
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_system_info():
    import platform
    system_info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.architecture()[0],
        "Machine": platform.machine(),
        "Processor": platform.processor()
    }
    return system_info

def handle_notes(action, note=None):
    from notes.store import NoteStore
    note_store = NoteStore()

    if action == "add" and note:
        note_store.add(note)
        return "Note added."
    elif action == "get":
        return note_store.get_all()
    elif action == "delete" and note:
        note_store.delete(note)
        return "Note deleted."
    else:
        return "Invalid action or missing note."
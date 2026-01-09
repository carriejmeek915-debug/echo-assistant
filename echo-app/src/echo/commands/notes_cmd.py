class NotesCommand:
    def __init__(self, memory_store):
        self.memory_store = memory_store

    def create_note(self, title, content):
        note_id = self.memory_store.add_note(title, content)
        return f"Note '{title}' created with ID {note_id}."

    def view_notes(self):
        notes = self.memory_store.get_all_notes()
        if not notes:
            return "No notes available."
        return "\n".join([f"{note['id']}: {note['title']} - {note['content']}" for note in notes])

    def delete_note(self, note_id):
        success = self.memory_store.delete_note(note_id)
        if success:
            return f"Note with ID {note_id} deleted."
        return f"Note with ID {note_id} not found."
class MemoryStore:
    def __init__(self, db_path='data/notes.db'):
        self.db_path = db_path
        self.notes = self.load_notes()

    def load_notes(self):
        # Load notes from the database
        # This is a placeholder for actual database loading logic
        return []

    def save_notes(self):
        # Save notes to the database
        # This is a placeholder for actual database saving logic
        pass

    def add_note(self, note):
        self.notes.append(note)
        self.save_notes()

    def get_notes(self):
        return self.notes

    def delete_note(self, note):
        if note in self.notes:
            self.notes.remove(note)
            self.save_notes()
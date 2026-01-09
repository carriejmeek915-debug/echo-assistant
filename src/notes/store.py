class NoteStore:
    def __init__(self, storage_file='notes.json'):
        self.storage_file = storage_file
        self.load_notes()

    def load_notes(self):
        try:
            with open(self.storage_file, 'r') as file:
                self.notes = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.notes = {}

    def save_notes(self):
        with open(self.storage_file, 'w') as file:
            json.dump(self.notes, file)

    def add_note(self, title, content):
        self.notes[title] = content
        self.save_notes()

    def get_note(self, title):
        return self.notes.get(title)

    def update_note(self, title, content):
        if title in self.notes:
            self.notes[title] = content
            self.save_notes()

    def delete_note(self, title):
        if title in self.notes:
            del self.notes[title]
            self.save_notes()

    def list_notes(self):
        return list(self.notes.keys())
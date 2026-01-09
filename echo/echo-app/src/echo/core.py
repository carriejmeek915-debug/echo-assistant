class Echo:
    def __init__(self):
        self.commands = {
            'time': self.get_time,
            'sysinfo': self.get_system_info,
            'notes': self.manage_notes,
        }
        self.memory = {}

    def get_time(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_system_info(self):
        import platform
        return {
            'OS': platform.system(),
            'Version': platform.version(),
            'Architecture': platform.architecture(),
        }

    def manage_notes(self, action, note=None):
        if action == 'add' and note:
            self.memory[note] = note
            return f"Note added: {note}"
        elif action == 'view':
            return self.memory
        elif action == 'delete' and note:
            if note in self.memory:
                del self.memory[note]
                return f"Note deleted: {note}"
            else:
                return "Note not found."
        return "Invalid action."

    def execute_command(self, command, *args):
        if command in self.commands:
            return self.commands[command](*args)
        return "Command not recognized."

    def run(self):
        while True:
            user_input = input("Echo> ")
            if user_input.lower() in ['exit', 'quit']:
                break
            command, *args = user_input.split()
            response = self.execute_command(command, *args)
            print(response)
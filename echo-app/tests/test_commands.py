import unittest
from echo.commands.time_cmd import get_current_time
from echo.commands.sysinfo_cmd import get_system_info
from echo.commands.notes_cmd import NotesManager

class TestCommands(unittest.TestCase):

    def test_get_current_time(self):
        current_time = get_current_time()
        self.assertIsNotNone(current_time)
        self.assertIn(":", current_time)  # Check if the time format is correct

    def test_get_system_info(self):
        system_info = get_system_info()
        self.assertIsInstance(system_info, dict)
        self.assertIn("OS", system_info)
        self.assertIn("CPU", system_info)

    def test_notes_manager(self):
        notes_manager = NotesManager()
        notes_manager.add_note("Test note")
        notes = notes_manager.get_notes()
        self.assertIn("Test note", notes)
        notes_manager.delete_note("Test note")
        self.assertNotIn("Test note", notes_manager.get_notes())

if __name__ == '__main__':
    unittest.main()
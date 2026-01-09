import unittest
from echo.memory.store import MemoryStore

class TestMemoryStore(unittest.TestCase):

    def setUp(self):
        self.memory_store = MemoryStore()

    def test_add_note(self):
        self.memory_store.add_note("Test note")
        self.assertIn("Test note", self.memory_store.get_notes())

    def test_get_notes_empty(self):
        self.assertEqual(self.memory_store.get_notes(), [])

    def test_delete_note(self):
        self.memory_store.add_note("Note to delete")
        self.memory_store.delete_note("Note to delete")
        self.assertNotIn("Note to delete", self.memory_store.get_notes())

    def test_persistence(self):
        self.memory_store.add_note("Persistent note")
        self.memory_store.save()
        new_memory_store = MemoryStore()
        new_memory_store.load()
        self.assertIn("Persistent note", new_memory_store.get_notes())

if __name__ == '__main__':
    unittest.main()
import unittest
from src.core.memory import Memory

class TestMemory(unittest.TestCase):
    def setUp(self):
        self.memory = Memory()

    def test_store_retrieve_data(self):
        self.memory.store_data('test_key', 'test_value')
        retrieved_value = self.memory.retrieve_data('test_key')
        self.assertEqual(retrieved_value, 'test_value')

    def test_retrieve_non_existent_data(self):
        retrieved_value = self.memory.retrieve_data('non_existent_key')
        self.assertIsNone(retrieved_value)

    def test_store_multiple_data(self):
        self.memory.store_data('key1', 'value1')
        self.memory.store_data('key2', 'value2')
        self.assertEqual(self.memory.retrieve_data('key1'), 'value1')
        self.assertEqual(self.memory.retrieve_data('key2'), 'value2')

    def test_clear_memory(self):
        self.memory.store_data('key', 'value')
        self.memory.clear_memory()
        retrieved_value = self.memory.retrieve_data('key')
        self.assertIsNone(retrieved_value)

if __name__ == '__main__':
    unittest.main()
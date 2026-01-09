import unittest
from src.core.tts import TextToSpeech

class TestTextToSpeech(unittest.TestCase):

    def setUp(self):
        self.tts = TextToSpeech()

    def test_synthesize_speech(self):
        text = "Hello, this is a test."
        result = self.tts.synthesize_speech(text)
        self.assertIsNotNone(result)
        self.assertTrue(result)  # Assuming the method returns True on success

    def test_synthesize_empty_text(self):
        text = ""
        with self.assertRaises(ValueError):
            self.tts.synthesize_speech(text)

    def test_synthesize_long_text(self):
        text = "This is a long text " * 100  # Simulating long text
        result = self.tts.synthesize_speech(text)
        self.assertIsNotNone(result)
        self.assertTrue(result)  # Assuming the method returns True on success

if __name__ == '__main__':
    unittest.main()
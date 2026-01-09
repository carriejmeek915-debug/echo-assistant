import unittest
from echo.tts.offline_tts import TextToSpeech

class TestTextToSpeech(unittest.TestCase):

    def setUp(self):
        self.tts = TextToSpeech()

    def test_speak(self):
        result = self.tts.speak("Hello, world!")
        self.assertTrue(result)

    def test_supported_languages(self):
        languages = self.tts.get_supported_languages()
        self.assertIn("en", languages)
        self.assertIn("es", languages)

    def test_set_voice(self):
        self.tts.set_voice("en-US")
        self.assertEqual(self.tts.current_voice, "en-US")

    def test_invalid_voice(self):
        with self.assertRaises(ValueError):
            self.tts.set_voice("invalid-voice")

if __name__ == '__main__':
    unittest.main()
from gtts import gTTS
import os

class OfflineTTS:
    def __init__(self, language='en'):
        self.language = language

    def speak(self, text):
        tts = gTTS(text=text, lang=self.language, slow=False)
        filename = 'temp_audio.mp3'
        tts.save(filename)
        os.system(f"start {filename}")  # For Windows, use 'start', for Linux use 'xdg-open', for macOS use 'open'

    def set_language(self, language):
        self.language = language

    def get_supported_languages(self):
        return gTTS.LANGUAGES.keys()
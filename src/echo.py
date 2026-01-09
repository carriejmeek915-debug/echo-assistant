# filepath: /echo-assistant/echo-assistant/src/echo.py

import sys
from core.memory import Memory
from core.commands import get_time, get_system_info, handle_notes
from core.tts import TextToSpeech
from core.recognizer import Recognizer
from core.startup import setup_startup
from services.time_service import fetch_current_time
from services.system_info import gather_system_info

class EchoAssistant:
    def __init__(self):
        self.memory = Memory()
        self.tts = TextToSpeech()
        self.recognizer = Recognizer()
        setup_startup()

    def run(self):
        self.tts.speak("Hello! I am your Echo Assistant. How can I help you today?")
        while True:
            command = self.recognizer.listen()
            if command:
                self.process_command(command)

    def process_command(self, command):
        if "time" in command:
            current_time = get_time()
            self.tts.speak(f"The current time is {current_time}.")
        elif "system info" in command:
            system_info = get_system_info()
            self.tts.speak(system_info)
        elif "note" in command:
            handle_notes(command, self.memory)
        elif "exit" in command:
            self.tts.speak("Goodbye!")
            sys.exit()
        else:
            self.tts.speak("I'm sorry, I didn't understand that.")

if __name__ == "__main__":
    assistant = EchoAssistant()
    assistant.run()
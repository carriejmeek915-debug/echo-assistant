class Voice:
    def __init__(self, name, language, gender):
        self.name = name
        self.language = language
        self.gender = gender

class VoiceManager:
    def __init__(self):
        self.voices = []

    def add_voice(self, name, language, gender):
        voice = Voice(name, language, gender)
        self.voices.append(voice)

    def get_voices(self):
        return self.voices

    def find_voice(self, name):
        for voice in self.voices:
            if voice.name == name:
                return voice
        return None

# Example usage
if __name__ == "__main__":
    voice_manager = VoiceManager()
    voice_manager.add_voice("English US", "en-US", "male")
    voice_manager.add_voice("English UK", "en-GB", "female")
    
    for voice in voice_manager.get_voices():
        print(f"Voice: {voice.name}, Language: {voice.language}, Gender: {voice.gender}")
from pydub import AudioSegment
import pyaudio
import wave

class AudioRecorder:
    def __init__(self, filename='output.wav'):
        self.filename = filename
        self.chunk = 1024
        self.format = pyaudio.paInt16
        self.channels = 2
        self.rate = 44100
        self.p = pyaudio.PyAudio()

    def start_recording(self):
        self.stream = self.p.open(format=self.format,
                                   channels=self.channels,
                                   rate=self.rate,
                                   input=True,
                                   frames_per_buffer=self.chunk)
        self.frames = []

        print("Recording...")
        while True:
            try:
                data = self.stream.read(self.chunk)
                self.frames.append(data)
            except KeyboardInterrupt:
                print("Recording stopped.")
                break

    def stop_recording(self):
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

        with wave.open(self.filename, 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.p.get_sample_size(self.format))
            wf.setframerate(self.rate)
            wf.writeframes(b''.join(self.frames))

        print(f"Recording saved to {self.filename}")

    def play_recording(self):
        sound = AudioSegment.from_wav(self.filename)
        play(sound)
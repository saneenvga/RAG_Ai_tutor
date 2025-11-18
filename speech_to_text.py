import sounddevice as sd
import numpy as np
import wavio
import speech_recognition as sr
from typing import Optional

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        self.fs = 44100 
        self.recording = None
        self.is_recording = False

    def start_recording(self):
        """Begin capturing audio from microphone"""
        if self.is_recording:
            print("Recording already in progress...")
            return
        self.is_recording = True
        print(" Recording started...")
        self.recording = sd.rec(int(600 * self.fs), samplerate=self.fs, channels=1, dtype='int16')
 
    def stop_recording(self, output_path: str) -> bool:
        """Stop recording and save audio to file"""
        if not self.is_recording:
            print("No active recording to stop.")
            return False

        self.is_recording = False
        sd.stop()

        try:
            audio_trimmed = self.recording[np.abs(self.recording) > 100]
            wavio.write(output_path, audio_trimmed, self.fs, sampwidth=2)
            print(f" Audio saved to {output_path}")
            return True
        except Exception as e:
            print(f"Error saving recording: {e}")
            return False

    def transcribe_audio_file(self, audio_file_path: str) -> Optional[str]:
        """Transcribe audio from a file"""
        try:
            with sr.AudioFile(audio_file_path) as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.record(source)
            text = self.recognizer.recognize_google(audio)
            return text.strip()
        except sr.UnknownValueError:
            return "Sorry, I could not understand the audio."
        except sr.RequestError as e:
            return f"Error with speech recognition service: {e}"
        except Exception as e:
            return f"Error transcribing audio: {e}"
    def save_audio_from_mic(self, output_path: str, duration: int = 5) -> bool:
        """
        Record audio from microphone and save to file (default: 5 seconds)
        """
        try:
            with sr.Microphone() as source:
                print(f"Recording for {duration} seconds...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=duration, phrase_time_limit=duration)
            with open(output_path, "wb") as f:
                f.write(audio.get_wav_data())
            print(f"Audio saved to {output_path}")
            return True
        except Exception as e:
            print(f"Error recording audio: {e}")
            return False

def transcribe_audio(audio_path: str) -> str:
    stt = SpeechToText()
    return stt.transcribe_audio_file(audio_path)

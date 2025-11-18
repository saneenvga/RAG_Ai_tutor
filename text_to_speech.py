from gtts import gTTS
import os
from typing import Optional

class TextToSpeech:
    def __init__(self, language: str = "en", slow: bool = False):
        """Initialize the TextToSpeech class"""
        self.language = language
        self.slow = slow
        print(f" TTS initialized with language={self.language}, slow={self.slow}")

    def text_to_audio_file(self, text: str, output_path: str) -> bool:
        """Convert text to speech and save as audio file"""
        try:
            if not text or len(text.strip()) == 0:
                print(" Empty text provided for TTS.")
                return False

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            print(f" Generating speech for text: {text[:80]}...")

            tts = gTTS(text=text, lang=self.language, slow=self.slow)
            tts.save(output_path)
            print(f" Audio saved to {output_path}")
            return True

        except Exception as e:
            print(f" Error converting text to speech: {e}")
            return False

    def text_to_audio_bytes(self, text: str) -> Optional[bytes]:
        """Convert text to speech and return audio bytes"""
        try:
            import io
            audio_buffer = io.BytesIO()
            tts = gTTS(text=text, lang=self.language, slow=self.slow)
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            return audio_buffer.read()
        except Exception as e:
            print(f" Error converting text to audio bytes: {e}")
            return None

    def speak_text(self, text: str, temp_dir: str = "./temp_audio") -> bool:
        """Convert text to speech and play it"""
        try:
            os.makedirs(temp_dir, exist_ok=True)
            temp_file = os.path.join(temp_dir, "temp_speech.mp3")
            success = self.text_to_audio_file(text, temp_file)
            if success:
                print(f" Speech ready at: {temp_file}")
                return True
            return False
        except Exception as e:
            print(f" Error in speak_text: {e}")
            return False


def speak_text(text: str) -> bool:
    tts = TextToSpeech()
    return tts.speak_text(text)


if __name__ == "__main__":
    tts = TextToSpeech()
    text = "Hello! I am your AI tutor, and I can help you learn about artificial intelligence."
    tts.text_to_audio_file(text, "./test_output.mp3")
    print(" Test audio generated successfully.")

import pyttsx3
import asyncio
import threading

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 200)  # Fast speech rate
engine.setProperty('voice', 'english')  # Default to English voice

def speak(text):
    """Speak the given text with minimal latency."""
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

async def speak_async(text):
    """Async version of speak function that doesn't block."""
    print(f"Jarvis: {text}")
    
    def _speak():
        engine.say(text)
        engine.runAndWait()
    
    # Run speech synthesis in a thread to avoid blocking
    await asyncio.to_thread(_speak)

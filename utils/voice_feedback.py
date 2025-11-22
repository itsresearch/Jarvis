import pyttsx3
import random

engine = pyttsx3.init()
feedbacks = [
    "Sure, I'm on it!",
    "Okay, working on that.",
    "Done! What next?",
    "Thank you for your command.",
    "All set! Let me know if you need anything else."
]
def speak(text=None):
    if not text:
        text = random.choice(feedbacks)
    print("🤖 Jarvis:", text)
    engine.say(text)
    engine.runAndWait()
import subprocess
import threading
import time
from utils.speaker import speak  # Your custom speak function

def threaded_speak(text, speak_func=speak):
    """Speak using a separate thread to avoid blocking."""
    threading.Thread(target=speak_func, args=(text,), daemon=True).start()

def open_app(command, speak_func=speak):
    """Open system applications based on voice command."""
    start_time = time.time()
    command = command.lower()  # Normalize input

    if "notepad" in command or "नोटप्याड" in command:
        print("🎯 Opening Notepad...")
        subprocess.Popen(["notepad"])  # non-blocking
        print(f"✅ Notepad opened in {time.time() - start_time:.2f}s")
        threaded_speak("Notepad is open. What next?", speak_func)

    elif "chrome" in command or "क्रोम" in command:
        print("🎯 Opening Chrome...")
        subprocess.Popen(["C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"])
        print(f"✅ Chrome opened in {time.time() - start_time:.2f}s")
        threaded_speak("Chrome is open. What else?", speak_func)

    elif "calculator" in command or "क्यालकुलेटर" in command:
        print("🎯 Opening Calculator...")
        subprocess.Popen(["calc"])
        print(f"✅ Calculator opened in {time.time() - start_time:.2f}s")
        threaded_speak("Calculator is ready.", speak_func)

    elif "paint" in command or "पेण्ट" in command:
        print("🎯 Opening Paint...")
        subprocess.Popen(["mspaint"])
        print(f"✅ Paint opened in {time.time() - start_time:.2f}s")
        threaded_speak("Paint is now open.", speak_func)

    else:
        print(f"❌ App not recognized in {time.time() - start_time:.2f}s")
        threaded_speak("Sorry, I could not recognize the app.", speak_func)

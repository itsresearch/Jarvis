import pywhatkit
import threading

def play_media(command, speak_callback=None):
    """Play media (e.g., YouTube video) based on voice command."""
    query = command.replace("play", "").replace("on youtube", "").strip()
    
    if speak_callback:
        speak_callback(f"Playing {query} on YouTube.")
    else:
        print(f"Playing {query} on YouTube.")
    
    threading.Thread(target=pywhatkit.playonyt, args=(query,)).start()
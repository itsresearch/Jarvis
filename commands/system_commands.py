from utils.speaker import speak  # Import speak from utils/speaker

def execute_system_command(command):
    """Execute generic system commands."""
    if "exit" in command or "bye" in command:
        speak("Goodbye!")
        exit()
    else:
        speak("Sorry, I don't know that command.")
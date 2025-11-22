import pyttsx3
import time
import threading
import subprocess
from datetime import datetime

class InstantJarvis:
    def __init__(self):
        print("⚡ Initializing Instant Jarvis...")
        
        # Initialize speech synthesis only
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 500)  # Ultra fast
        self.engine.setProperty('voice', 'english')
        
        print("⚡ Instant Jarvis ready!")
    
    def speak(self, text):
        """Instant speech synthesis."""
        print(f"Jarvis: {text}")
        threading.Thread(target=self._speak_thread, args=(text,), daemon=True).start()
    
    def _speak_thread(self, text):
        """Thread for speech synthesis."""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass
    
    def get_time(self):
        """Get current time."""
        return datetime.now().strftime("%I:%M %p")
    
    def open_notepad(self):
        """Open notepad."""
        try:
            subprocess.Popen(["notepad"])
            return True
        except:
            return False
    
    def open_calculator(self):
        """Open calculator."""
        try:
            subprocess.Popen(["calc"])
            return True
        except:
            return False
    
    def open_chrome(self):
        """Open Chrome."""
        try:
            subprocess.Popen(["C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"])
            return True
        except:
            return False
    
    def process_command(self, command):
        """Process commands instantly."""
        command = command.lower()
        
        try:
            if "notepad" in command:
                self.speak("Opening Notepad!")
                self.open_notepad()
                
            elif "calculator" in command:
                self.speak("Opening Calculator!")
                self.open_calculator()
                
            elif "chrome" in command:
                self.speak("Opening Chrome!")
                self.open_chrome()
                
            elif "time" in command:
                time_str = self.get_time()
                self.speak(f"Time is {time_str}")
                
            elif "how are you" in command:
                self.speak("I'm excellent!")
                
            elif "what can you do" in command or "help" in command:
                self.speak("I can open apps and tell time!")
                
            elif "thank you" in command or "thanks" in command:
                self.speak("You're welcome!")
                
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak("Goodbye!")
                return False
                
            else:
                self.speak("I don't understand that command!")
                
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Error!")
        
        return True
    
    def run(self):
        """Main instant loop."""
        print("⚡ Instant Jarvis starting...")
        self.speak("Ready!")
        
        try:
            while True:
                # Get input from user
                command = input("Command: ").strip()
                
                if command:
                    # Process command
                    if not self.process_command(command):
                        break  # Exit requested
                    print("What else?")
                else:
                    print("Please enter a command!")
                        
        except KeyboardInterrupt:
            print("Shutting down...")
            self.speak("Goodbye!")

def main():
    """Main function."""
    jarvis = InstantJarvis()
    jarvis.run()

if __name__ == "__main__":
    main() 
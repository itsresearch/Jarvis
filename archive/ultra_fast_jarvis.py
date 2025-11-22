import speech_recognition as sr
import pyttsx3
import time
from utils.time_news import get_time
from commands.app_control import open_app
from commands.create_docs import generate_pdf
from commands.play_media import play_media
from commands.system_commands import execute_system_command

class UltraFastJarvis:
    def __init__(self):
        # Initialize speech synthesis - ULTRA FAST
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 350)  # Ultra fast
        self.engine.setProperty('voice', 'english')
        
        # Initialize speech recognition - OPTIMIZED
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 100  # Super sensitive
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.3  # Very short pause
        self.recognizer.non_speaking_duration = 0.2
        
        # Initialize microphone once
        self.mic = sr.Microphone()
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
        
        print("🚀 Ultra Fast Jarvis initialized!")
    
    def speak(self, text):
        """Ultra-fast speech synthesis."""
        print(f"Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen_for_command(self):
        """Listen for voice command with ultra speed."""
        print("🎙 Listening...")
        
        try:
            with self.mic as source:
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
            
            # Try English first (faster)
            try:
                command = self.recognizer.recognize_google(audio, language='en-US')
                print(f"✅ Recognized: {command}")
                return command.lower()
            except sr.UnknownValueError:
                print("❓ Could not understand")
                return None
                    
        except sr.WaitTimeoutError:
            print("⏰ Timeout")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def process_command(self, command):
        """Process commands with ultra speed."""
        try:
            if "open" in command:
                open_app(command, self.speak)
                self.speak("Opened!")
                
            elif "play" in command and "youtube" in command:
                play_media(command, self.speak)
                self.speak("Playing!")
                
            elif "time" in command:
                time_str = get_time()
                self.speak(f"Time is {time_str}")
                
            elif "news" in command:
                self.speak("Getting news...")
                
            elif "generate pdf" in command or "pdf" in command:
                generate_pdf()
                self.speak("PDF created!")
                
            elif "read messages" in command or "messages" in command:
                self.speak("Message from John: Hi, how are you?")
                
            elif "reply message" in command or "reply" in command:
                self.speak("Say your reply")
                reply = self.listen_for_command()
                if reply:
                    self.speak(f"Replying: {reply}")
                    
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak("Goodbye!")
                return False
                
            else:
                execute_system_command(command, self.speak)
                self.speak("Done!")
                
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Error occurred")
        
        return True
    
    def run(self):
        """Main ultra-fast loop."""
        self.speak("Hello! I'm Jarvis. Say commands directly!")
        
        while True:
            command = self.listen_for_command()
            
            if command:
                if not self.process_command(command):
                    break  # Exit requested
                self.speak("What else?")
            else:
                self.speak("Try again")

def main():
    """Main function."""
    print("🚀 Starting Ultra Fast Jarvis...")
    jarvis = UltraFastJarvis()
    jarvis.run()

if __name__ == "__main__":
    main() 
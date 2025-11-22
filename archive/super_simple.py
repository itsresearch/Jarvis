import speech_recognition as sr
import pyttsx3
import time
import threading
from utils.time_news import get_time, fetch_news
from commands.app_control import open_app
from commands.create_docs import generate_pdf
from commands.play_media import play_media
from commands.system_commands import execute_system_command

class SuperSimpleJarvis:
    def __init__(self):
        print("⚡ Initializing Super Simple Jarvis...")
        
        # Initialize speech synthesis
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 400)
        self.engine.setProperty('voice', 'english')
        
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 50
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.2
        
        # Initialize microphone
        self.mic = sr.Microphone()
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.2)
        
        print("⚡ Super Simple Jarvis ready!")
    
    def speak(self, text):
        """Simple speech synthesis."""
        print(f"Jarvis: {text}")
        threading.Thread(target=self._speak_thread, args=(text,), daemon=True).start()
    
    def _speak_thread(self, text):
        """Thread for speech synthesis."""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass
    
    def listen(self):
        """Simple listening."""
        print("🎙 Listening...")
        
        try:
            with self.mic as source:
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
            
            command = self.recognizer.recognize_google(audio, language='en-US')
            print(f"✅ Recognized: {command}")
            return command.lower()
                    
        except sr.WaitTimeoutError:
            print("⏰ Timeout")
            return None
        except sr.UnknownValueError:
            print("❓ Could not understand")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def process_command(self, command):
        """Process commands."""
        try:
            if "open" in command:
                self.speak("Opening!")
                threading.Thread(target=open_app, args=(command, self.speak), daemon=True).start()
                
            elif "play" in command and "youtube" in command:
                self.speak("Playing!")
                threading.Thread(target=play_media, args=(command, self.speak), daemon=True).start()
                
            elif "time" in command:
                time_str = get_time()
                self.speak(f"Time: {time_str}")
                
            elif "news" in command:
                self.speak("Getting news...")
                threading.Thread(target=self._get_news, daemon=True).start()
                
            elif "generate pdf" in command or "pdf" in command:
                self.speak("Creating PDF!")
                threading.Thread(target=self._create_pdf, daemon=True).start()
                
            elif "read messages" in command or "messages" in command:
                self.speak("Message from John: Hi!")
                
            elif "reply message" in command or "reply" in command:
                self.speak("What's your reply?")
                reply = self.listen()
                if reply:
                    self.speak(f"Sending: {reply}")
                    
            elif "how are you" in command:
                self.speak("Great!")
                
            elif "what can you do" in command or "help" in command:
                self.speak("I can open apps, play music, tell time, create PDFs!")
                
            elif "thank you" in command or "thanks" in command:
                self.speak("Welcome!")
                
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak("Goodbye!")
                return False
                
            else:
                self.speak("Handling that!")
                threading.Thread(target=execute_system_command, args=(command, self.speak), daemon=True).start()
                
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Error!")
        
        return True
    
    def _get_news(self):
        """Get news in background."""
        try:
            news = fetch_news()
            self.speak(f"News: {news}")
        except:
            self.speak("News unavailable!")
    
    def _create_pdf(self):
        """Create PDF in background."""
        try:
            generate_pdf()
            self.speak("PDF done!")
        except:
            self.speak("PDF creation failed!")
    
    def run(self):
        """Main simple loop."""
        print("⚡ Super Simple Jarvis starting...")
        self.speak("Ready!")
        
        try:
            while True:
                # Listen for command directly
                command = self.listen()
                
                if command:
                    # Process command
                    if not self.process_command(command):
                        break  # Exit requested
                    self.speak("What else?")
                else:
                    self.speak("Try again!")
                        
        except KeyboardInterrupt:
            print("Shutting down...")
            self.speak("Goodbye!")

def main():
    """Main function."""
    jarvis = SuperSimpleJarvis()
    jarvis.run()

if __name__ == "__main__":
    main() 
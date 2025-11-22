import threading
import time
import queue
import os
import json
import pyaudio
import pyttsx3
import speech_recognition as sr
from vosk import Model, KaldiRecognizer
from utils.time_news import get_time, fetch_news
from commands.app_control import open_app
from commands.create_docs import generate_pdf
from commands.play_media import play_media
from commands.system_commands import execute_system_command

class HybridJarvis:
    def __init__(self):
        print("🚀 Initializing Hybrid Jarvis...")
        
        # Initialize non-blocking speech synthesis
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 400)  # Ultra fast
        self.engine.setProperty('voice', 'english')
        
        # Initialize Vosk for wake word
        print("🔧 Loading Vosk model...")
        self.model = None
        self.vosk_available = False
        
        try:
            model_path = "vosk-model-small-en-us-0.15"
            if os.path.exists(model_path):
                model_files = os.listdir(model_path)
                if any(f.endswith('.mdl') or f in ['am', 'conf', 'graph'] for f in model_files):
                    self.model = Model(model_path)
                    self.vosk_available = True
                    print("✅ Vosk model loaded!")
                else:
                    print("❌ Vosk model files not found")
            else:
                print("❌ Vosk model folder not found")
        except Exception as e:
            print(f"❌ Vosk model error: {e}")
        
        # Initialize audio stream for Vosk
        if self.vosk_available:
            try:
                self.pa = pyaudio.PyAudio()
                self.stream = self.pa.open(
                    format=pyaudio.paInt16,
                    channels=1,
                    rate=16000,
                    input=True,
                    frames_per_buffer=8000
                )
                print("✅ Audio stream initialized!")
            except Exception as e:
                print(f"❌ Audio stream error: {e}")
                self.vosk_available = False
        
        # Initialize online recognition as backup
        self.online_recognizer = sr.Recognizer()
        self.online_recognizer.energy_threshold = 50
        self.online_recognizer.dynamic_energy_threshold = True
        self.online_recognizer.pause_threshold = 0.3
        self.online_recognizer.non_speaking_duration = 0.2
        
        # Initialize microphone for online
        self.mic = sr.Microphone()
        with self.mic as source:
            self.online_recognizer.adjust_for_ambient_noise(source, duration=0.2)
        
        # Control flags
        self.should_stop = False
        
        print("🚀 Hybrid Jarvis ready!")
    
    def speak_non_blocking(self, text):
        """Non-blocking speech synthesis."""
        print(f"Jarvis: {text}")
        threading.Thread(target=self._speak_thread, args=(text,), daemon=True).start()
    
    def _speak_thread(self, text):
        """Thread for speech synthesis."""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass
    
    def listen_offline(self):
        """Listen using Vosk."""
        if not self.vosk_available or not self.model:
            return None
            
        try:
            recognizer = KaldiRecognizer(self.model, 16000)
            start_time = time.time()
            
            while time.time() - start_time < 2:
                try:
                    data = self.stream.read(4000, exception_on_overflow=False)
                    if recognizer.AcceptWaveform(data):
                        result = json.loads(recognizer.Result())
                        text = result.get('text', '').strip().lower()
                        if text:
                            print(f"✅ Offline: {text}")
                            return text
                except Exception as e:
                    print(f"Offline error: {e}")
                    break
            
            return None
        except Exception as e:
            print(f"Vosk error: {e}")
            return None
    
    def listen_online(self):
        """Listen using Google Speech API."""
        print("🎙 Listening online...")
        
        try:
            with self.mic as source:
                audio = self.online_recognizer.listen(source, timeout=1, phrase_time_limit=2)
            
            command = self.online_recognizer.recognize_google(audio, language='en-US')
            print(f"✅ Online: {command}")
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
    
    def listen_for_command(self):
        """Listen with offline priority, online fallback."""
        # Try offline first
        command = self.listen_offline()
        if command:
            return command
        
        # Fallback to online
        return self.listen_online()
    
    def process_command_hybrid(self, command):
        """Process commands with hybrid execution."""
        try:
            if "open" in command:
                self.speak_non_blocking("Opening!")
                threading.Thread(target=open_app, args=(command, self.speak_non_blocking), daemon=True).start()
                
            elif "play" in command and "youtube" in command:
                self.speak_non_blocking("Playing!")
                threading.Thread(target=play_media, args=(command, self.speak_non_blocking), daemon=True).start()
                
            elif "time" in command:
                time_str = get_time()
                self.speak_non_blocking(f"Time: {time_str}")
                
            elif "news" in command:
                self.speak_non_blocking("Getting news...")
                threading.Thread(target=self._get_news_task, daemon=True).start()
                
            elif "generate pdf" in command or "pdf" in command:
                self.speak_non_blocking("Creating PDF!")
                threading.Thread(target=self._create_pdf_task, daemon=True).start()
                
            elif "read messages" in command or "messages" in command:
                self.speak_non_blocking("Message from John: Hi!")
                
            elif "reply message" in command or "reply" in command:
                self.speak_non_blocking("What's your reply?")
                reply = self.listen_for_command()
                if reply:
                    self.speak_non_blocking(f"Sending: {reply}")
                    
            elif "how are you" in command:
                self.speak_non_blocking("Excellent!")
                
            elif "what can you do" in command or "help" in command:
                self.speak_non_blocking("I can open apps, play music, tell time, create PDFs, get news!")
                
            elif "thank you" in command or "thanks" in command:
                self.speak_non_blocking("You're welcome!")
                
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak_non_blocking("Goodbye!")
                return False
                
            else:
                self.speak_non_blocking("Handling that!")
                threading.Thread(target=execute_system_command, args=(command, self.speak_non_blocking), daemon=True).start()
                
        except Exception as e:
            print(f"Error: {e}")
            self.speak_non_blocking("Error!")
        
        return True
    
    def _get_news_task(self):
        """Get news in background."""
        try:
            news = fetch_news()
            self.speak_non_blocking(f"News: {news}")
        except:
            self.speak_non_blocking("News unavailable!")
    
    def _create_pdf_task(self):
        """Create PDF in background."""
        try:
            generate_pdf()
            self.speak_non_blocking("PDF done!")
        except:
            self.speak_non_blocking("PDF creation failed!")
    
    def wake_word_detection(self):
        """Wake word detection using Vosk."""
        print("🎧 Listening for 'Jarvis'...")
        
        if not self.vosk_available or not self.model:
            return False
            
        try:
            wake_recognizer = KaldiRecognizer(self.model, 16000)
            start_time = time.time()
            
            while time.time() - start_time < 3:
                try:
                    data = self.stream.read(4000, exception_on_overflow=False)
                    if wake_recognizer.AcceptWaveform(data):
                        result = json.loads(wake_recognizer.Result())
                        text = result.get('text', '').lower()
                        
                        if "jarvis" in text:
                            print("✅ Wake word detected!")
                            return True
                            
                except Exception as e:
                    continue
            
            return False
        except Exception as e:
            print(f"Wake word error: {e}")
            return False
    
    def run(self):
        """Main hybrid loop."""
        print("🚀 Hybrid Jarvis starting...")
        self.speak_non_blocking("Ready!")
        
        try:
            while True:
                # Wait for wake word
                if self.wake_word_detection():
                    self.speak_non_blocking("Yes!")
                    
                    # Listen for command
                    command = self.listen_for_command()
                    
                    if command:
                        # Process command
                        if not self.process_command_hybrid(command):
                            break  # Exit requested
                        self.speak_non_blocking("What else?")
                    else:
                        self.speak_non_blocking("Try again!")
                        
        except KeyboardInterrupt:
            print("Shutting down...")
            self.speak_non_blocking("Goodbye!")
        finally:
            if self.vosk_available:
                try:
                    self.stream.stop_stream()
                    self.stream.close()
                    self.pa.terminate()
                except:
                    pass

def main():
    """Main function."""
    jarvis = HybridJarvis()
    jarvis.run()

if __name__ == "__main__":
    main() 
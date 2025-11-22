import speech_recognition as sr
import pyttsx3
import time
import threading
import queue
import subprocess
import os
from datetime import datetime
from utils.time_news import get_time, fetch_news
from commands.app_control import open_app
from commands.create_docs import generate_pdf
from commands.play_media import play_media
from commands.system_commands import execute_system_command

# Optional AI integration
try:
    from utils.ai_services import AIServices
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False

class FastJarvis:
    def __init__(self):
        print("⚡ Initializing Fast Jarvis...")
        
        # Initialize speech synthesis - FAST
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 300)
        self.engine_lock = threading.Lock()
        
        # Initialize speech recognition - FAST
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = False
        self.recognizer.pause_threshold = 0.4
        self.recognizer.non_speaking_duration = 0.3
        self.recognizer.operation_timeout = 0.5
        
        # Control flags
        self.should_stop = False
        self.active_listening = False
        self.command_queue = queue.Queue()
        self.vosk_model = None
        self.vosk_loaded = False
        self.mic_initialized = False
        
        # AI integration (optional)
        self.ai_services = None
        if AI_AVAILABLE:
            try:
                self.ai_services = AIServices()
                print("🤖 AI services available!")
            except Exception as e:
                print(f"⚠️ AI services not available: {e}")
                self.ai_services = None
        
        # Start background threads immediately (non-daemon to keep program alive)
        self.init_thread = threading.Thread(target=self._background_init)
        self.listen_thread = threading.Thread(target=self._continuous_listener)
        self.process_thread = threading.Thread(target=self._command_processor)
        
        self.init_thread.start()
        self.listen_thread.start()
        self.process_thread.start()
        
        print("⚡ Fast Jarvis ready!")
    
    def _background_init(self):
        """Background initialization for slow operations."""
        try:
            # Initialize Vosk in background
            try:
                import vosk
                import os
                model_path = "model"
                if os.path.exists(model_path):
                    self.vosk_model = vosk.Model(model_path)
                    self.vosk_loaded = True
                    print("✅ Vosk loaded in background")
            except Exception as e:
                print(f"⚠️ Vosk not available: {e}")
            
            # Initialize microphone with better error handling
            try:
                print("🎤 Initializing microphone...")
                # Try to get the default microphone
                mic_list = sr.Microphone.list_microphone_names()
                if not mic_list:
                    print("❌ No microphones found!")
                    return
                
                print(f"🎤 Found {len(mic_list)} microphones")
                
                # Create microphone instance
                self.mic = sr.Microphone()
                
                # Test microphone
                with self.mic as source:
                    print("🎤 Testing microphone...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    print("✅ Microphone calibrated successfully")
                    self.mic_initialized = True
                    
            except Exception as e:
                print(f"⚠️ Microphone initialization error: {e}")
                print("🎤 Will try to use microphone without calibration")
                self.mic_initialized = True  # Still try to use it
                
        except Exception as e:
            print(f"⚠️ Background init error: {e}")
    
    def speak(self, text):
        """Non-blocking speech synthesis."""
        print(f"Jarvis: {text}")
        threading.Thread(target=self._speak_thread, args=(text,), daemon=True).start()
    
    def _speak_thread(self, text):
        """Thread for speech synthesis with lock."""
        try:
            with self.engine_lock:
                self.engine.say(text)
                self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")
    
    def _continuous_listener(self):
        """Continuous background listener."""
        print("🎙️ Listener thread started - waiting for wake word...")
        
        # Wait for microphone to initialize
        while not self.mic_initialized and not self.should_stop:
            time.sleep(0.1)
        
        if self.should_stop:
            return
        
        while not self.should_stop:
            try:
                # Use the initialized microphone
                with self.mic as source:
                    print("Listening for wake word...")
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                
                command = None
                
                # Try Vosk only if loaded
                if self.vosk_loaded:
                    try:
                        command = self.recognizer.recognize_vosk(audio, model=self.vosk_model).lower()
                        print(f"✅ Vosk: {command}")
                    except:
                        pass
                
                # Always try Google as fallback
                if not command:
                    try:
                        command = self.recognizer.recognize_google(audio, language='en-US').lower()
                        print(f"✅ Google: {command}")
                    except:
                        continue
                
                # Check for wake word
                if "jarvis" in command:
                    self.active_listening = True
                    self.speak("Yes!")
                    print("🎙️ Active listening enabled...")
                    
                    # Listen for command
                    try:
                        with self.mic as source:
                            print("Listening for command...")
                            audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                        
                        command = None
                        
                        # Try Vosk only if loaded
                        if self.vosk_loaded:
                            try:
                                command = self.recognizer.recognize_vosk(audio, model=self.vosk_model).lower()
                                print(f"✅ Vosk command: {command}")
                            except:
                                pass
                        
                        # Always try Google as fallback
                        if not command:
                            try:
                                command = self.recognizer.recognize_google(audio, language='en-US').lower()
                                print(f"✅ Google command: {command}")
                            except:
                                self.speak("I didn't catch that. Try again.")
                                continue
                        
                        # Add command to queue
                        self.command_queue.put(command)
                        self.active_listening = False
                        print("🎙️ Command added to queue")
                        
                    except sr.WaitTimeoutError:
                        self.speak("I didn't hear anything. Try again.")
                        self.active_listening = False
                        continue
                    except Exception as e:
                        print(f"❌ Command listening error: {e}")
                        self.speak("Error listening for command.")
                        self.active_listening = False
                        continue
                
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"❌ Listening error: {e}")
                continue
        print("Listener thread stopped")
    
    def _command_processor(self):
        """Process commands from the queue."""
        print("⚙️ Command processor thread started")
        while not self.should_stop:
            try:
                # Get command from queue with very short timeout
                command = self.command_queue.get(timeout=0.05)
                print(f"Processing command: {command}")
                self._execute_command(command)
                self.command_queue.task_done()
            except queue.Empty:
                continue
            except Exception as e:
                print(f"❌ Processing error: {e}")
        print("Command processor thread stopped")
    
    def _execute_command(self, command):
        """Execute a command."""
        try:
            if "open" in command:
                self.speak("Opening!")
                threading.Thread(target=open_app, args=(command, self.speak), daemon=True).start()
                
            elif "play" in command and "youtube" in command:
                self.speak("Playing!")
                threading.Thread(target=play_media, args=(command, self.speak), daemon=True).start()
                
            elif "time" in command:
                time_str = get_time()
                self.speak(f"The time is {time_str}")
                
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
                threading.Thread(target=self._handle_reply, daemon=True).start()
                    
            elif "how are you" in command:
                self.speak("I'm excellent! Ready to assist you.")
                
            elif "what can you do" in command or "help" in command:
                self.speak("I can open apps, play music, tell time, create PDFs, get news!")
                
            elif "thank you" in command or "thanks" in command:
                self.speak("You're welcome!")
                
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak("Goodbye!")
                self.should_stop = True
                
            else:
                # Try AI response if available
                if self.ai_services:
                    try:
                        ai_response = self.ai_services.smart_response(command)
                        self.speak(ai_response)
                    except Exception as e:
                        print(f"AI response error: {e}")
                        self.speak("Executing command!")
                        threading.Thread(target=execute_system_command, args=(command, self.speak), daemon=True).start()
                else:
                    self.speak("Executing command!")
                    threading.Thread(target=execute_system_command, args=(command, self.speak), daemon=True).start()
                
        except Exception as e:
            print(f"Command error: {e}")
            self.speak("Sorry, I couldn't process that command.")
    
    def _handle_reply(self):
        """Handle reply command in a separate thread."""
        try:
            self.active_listening = True
            self.speak("Listening for your reply...")
            
            reply = None
            for _ in range(20):  # Shorter wait time
                try:
                    reply = self.command_queue.get(timeout=0.1)
                    self.command_queue.task_done()
                    break
                except queue.Empty:
                    continue
            
            if reply:
                self.speak(f"Sending: {reply}")
            else:
                self.speak("No reply detected.")
                
        except Exception as e:
            print(f"Reply error: {e}")
            self.speak("Error processing reply.")
        finally:
            self.active_listening = False
    
    def _get_news(self):
        """Get news in background."""
        try:
            news = fetch_news()
            self.speak(f"Top news: {news}")
        except:
            self.speak("News unavailable!")
    
    def _create_pdf(self):
        """Create PDF in background."""
        try:
            generate_pdf()
            self.speak("PDF created successfully!")
        except:
            self.speak("PDF creation failed!")
    
    def run(self):
        """Main fast loop."""
        print("⚡ Fast Jarvis starting...")
        self.speak("Ready!")
        
        try:
            # Keep the main thread alive
            while not self.should_stop:
                time.sleep(0.1)  # Small sleep to prevent high CPU usage
                
        except KeyboardInterrupt:
            print("Shutting down...")
            self.speak("Goodbye!")
            self.should_stop = True
        except Exception as e:
            print(f"Unexpected error: {e}")
            self.speak("Error occurred!")
            self.should_stop = True
        finally:
            # Wait for threads to finish
            self.init_thread.join()
            self.listen_thread.join()
            self.process_thread.join()
            print("All threads stopped")

def main():
    """Main function."""
    try:
        jarvis = FastJarvis()
        jarvis.run()
    except Exception as e:
        print(f"Fatal error: {e}")

if __name__ == "__main__":
    main()
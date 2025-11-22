#!/usr/bin/env python3
"""
Advanced AI-Enhanced Jarvis
Uses AI for command interpretation instead of if/elif/else conditions
"""
from utils.llm_services import chat_openai, chat_huggingface, chat_local
from utils.voice_feedback import speak
from utils.automation import file_crud, open_notepad_and_type, close_app, read_notepad, web_search_and_read, fill_form_example
import speech_recognition as sr
import pyttsx3
import threading
import queue
import time
import subprocess
import webbrowser
import pyautogui
import random
import os
import sys
from datetime import datetime
import numpy as np

# Import AI components
try:
    from utils.ai_services import AIServices
    from utils.ai_command_interpreter import ai_interpreter
    from commands.ai_commands import AICommands
    from voice.ai_recognizer import AIRecognizer
    AI_AVAILABLE = True
except ImportError as e:
    print(f"AI components not available: {e}")
    AI_AVAILABLE = False

# Import traditional components
try:
    from commands.app_control import open_app
    from commands.play_media import play_media
    from utils.speaker import speak
    from utils.time_news import get_time, get_news
    TRADITIONAL_AVAILABLE = True
except ImportError as e:
    print(f"Traditional components not available: {e}")
    TRADITIONAL_AVAILABLE = False

class AdvancedAIJarvis:
    def __init__(self):
        """Initialize Advanced AI Jarvis with AI-based command interpretation"""
        print("🤖 Initializing Advanced AI Jarvis...")
        
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 100
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        self.recognizer.non_speaking_duration = 0.5
        self.recognizer.operation_timeout = 3.0
        
        # Initialize speech synthesis
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Slower speech
        self.engine.setProperty('volume', 0.9)
        
        # Try to set a more robotic voice
        voices = self.engine.getProperty('voices')
        if voices:
            # Try to find a more robotic-sounding voice
            for voice in voices:
                if 'robot' in voice.name.lower() or 'ai' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
            else:
                # Use the first available voice
                self.engine.setProperty('voice', voices[0].id)
        
        # Initialize AI components
        self.ai_services = AIServices() if AI_AVAILABLE else None
        self.ai_commands = AICommands(self.ai_services) if AI_AVAILABLE else None       
        self.ai_recognizer = AIRecognizer(self.ai_services) if AI_AVAILABLE else None
        
        # Command processing
        self.command_queue = queue.Queue()
        self.conversation_mode = True
        self.active_tasks = set()
        self.task_lock = threading.Lock()
        
        # Nepali language support
        self.nepali_commands = {
            'खोल्नुहोस्': 'open',
            'बजाउनुहोस्': 'play',
            'खोज्नुहोस्': 'search',
            'लेख्नुहोस्': 'write',
            'समय': 'time',
            'मौसम': 'weather',
            'समाचार': 'news',
            'नमस्ते': 'hello',
            'धन्यवाद': 'thank you'
        }
        
        print("✅ Advanced AI Jarvis initialized successfully!")

    def speak(self, text):
        """Speak text with interruption detection"""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")

    def stop_speaking(self):
        """Stop current speech"""
        try:
            self.engine.stop()
        except Exception as e:
            print(f"Stop speech error: {e}")

    def _detect_speech_start(self, audio_data):
        """Detect if user starts speaking to interrupt Jarvis"""
        try:
            # Convert audio to numpy array for analysis
            audio_np = np.frombuffer(audio_data.frame_data, dtype=np.int16)
            
            # Calculate energy level
            energy = np.sqrt(np.mean(audio_np**2))
            
            # If energy is high, user might be speaking
            if energy > 1000:  # Adjust threshold as needed
                self.stop_speaking()
                return True
        except Exception as e:
            print(f"Speech detection error: {e}")
        return False

    def _parse_vosk_result(self, vosk_result):
        """Parse Vosk JSON result to extract text"""
        try:
            if isinstance(vosk_result, str):
                # Try to parse as JSON
                import json
                result = json.loads(vosk_result)
                return result.get('text', '')
            elif isinstance(vosk_result, dict):
                return vosk_result.get('text', '')
            else:
                return str(vosk_result)
        except Exception as e:
            print(f"Vosk parsing error: {e}")
            return str(vosk_result)

    def _continuous_listener(self):
        """Continuously listen for commands using AI-enhanced recognition"""
        print("🎤 Starting continuous listening...")
        
        # Create a single microphone instance
        continuous_mic = sr.Microphone()
        
        # Adjust for ambient noise once
        with continuous_mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        while True:
            try:
                with continuous_mic as source:
                    print("🎙️ Listening...")
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=8)
                
                # Try Google Speech first, then Vosk
                try:
                    command = self.recognizer.recognize_google(audio, language='en-US')
                    print(f"🎯 Recognized: {command}")
                except sr.UnknownValueError:
                    print("🔇 No speech detected")
                    continue
                except sr.RequestError:
                    print("🌐 Google Speech failed, trying Vosk...")
                    try:
                        if AI_AVAILABLE and self.ai_recognizer:
                            vosk_result = self.ai_recognizer.recognize_with_vosk(audio)
                            command = self._parse_vosk_result(vosk_result)
                            print(f"🎯 Vosk recognized: {command}")
                        else:
                            continue
                    except Exception as e:
                        print(f"❌ Vosk failed: {e}")
                        continue
                
                # Put command in queue for processing
                if command.strip():
                    self.command_queue.put(command)
                
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"❌ Listening error: {e}")
                continue

    def _execute_ai_command(self, command):
        """Unified AI command handler: CRUD, LLM, voice, automation"""
        try:
            print(f"🤖 AI interpreting: {command}")
            interpretation = ai_interpreter.interpret_command(command)
            print(f"📊 AI Interpretation: {interpretation}")

            category = interpretation.get('category', 'unknown')
            action = interpretation.get('action', 'unknown')
            target = interpretation.get('target', '')
            confidence = interpretation.get('confidence', 0.0)
            language = interpretation.get('language', 'english')

            with self.task_lock:
                self.active_tasks.add(f"{category}_{action}")

            # Unified handler
            if confidence > 0.5:
                self.unified_handle_command(category, action, target, command)
            else:
                speak("I didn't understand that clearly. Could you repeat?")

        except Exception as e:
            print(f"❌ AI command execution error: {e}")
            speak("Sorry, there was an error processing your command.")
        finally:
            with self.task_lock:
                self.active_tasks.discard(f"{category}_{action}")

    def unified_handle_command(self, category, action, target, original_command):
        # --- FILE CRUD ---
        if category == "file":
            if action in ["create", "read", "update", "delete"]:
                # Example: "create file test.txt with hello world"
                content = None
                if action in ["create", "update"]:
                    # Try to extract content from the command
                    parts = original_command.split("with", 1)
                    if len(parts) == 2:
                        content = parts[1].strip()
                file_crud(action, target, content)
                return

        # --- APP AUTOMATION ---
        if category == "app":
            if action == "open":
                open_notepad_and_type(target)
            elif action == "close":
                close_app(target)
            elif action == "read":
                read_notepad()
            else:
                speak("App action not supported yet.")
            return

        # --- WEB AUTOMATION ---
        if category == "web":
            if action == "search":
                web_search_and_read(target)
            elif action == "fillform":
                fill_form_example()
            else:
                speak("Web action not supported yet.")
            return

        # --- CHAT/LLM ---
        if category == "chat":
            # Use OpenAI by default, fallback to HuggingFace/local if needed
            try:
                response = chat_openai(original_command)
            except Exception:
                try:
                    response = chat_huggingface(original_command)
                except Exception:
                    response = chat_local(original_command)
            speak(response)
            return

        # --- AUTOMATION (pyautogui) ---
        if category == "automation":
            self._handle_automation_command(target)
            return

        # --- MEDIA, SYSTEM, INFO, etc. ---
        if category == "media":
            self._handle_media_command(target)
            return
        if category == "system":
            self._handle_system_command(target)
            return
        if category == "info":
            self._handle_info_command(target)
            return
        if category == "write":
            self._handle_write_command(target)
            return

        # --- Fallback ---
        speak("Sorry, I can't do that yet.")

    def _handle_app_command(self, target):
        """Handle app opening commands"""
        if not target:
            self.speak("What app would you like me to open?")
            return
        
        print(f"🖥️ Opening app: {target}")
        
        # Enhanced app mappings
        app_mappings = {
            'chrome': [
                r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
                'chrome.exe'
            ],
            'brave': [
                r'C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe',
                r'C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe',
                'brave.exe'
            ],
            'notepad': [
                r'C:\Windows\System32\notepad.exe',
                'notepad.exe'
            ],
            'calculator': [
                r'C:\Windows\System32\calc.exe',
                'calc.exe'
            ],
            'paint': [
                r'C:\Windows\System32\mspaint.exe',
                'mspaint.exe'
            ],
            'spotify': [
                r'C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe',
                'spotify.exe'
            ],
            'gmail': ['https://mail.google.com'],
            'facebook': ['https://www.facebook.com'],
            'youtube': ['https://www.youtube.com']
        }
        
        # Try to find and open the app
        target_lower = target.lower()
        app_found = False
        
        for app_name, paths in app_mappings.items():
            if app_name in target_lower:
                for path in paths:
                    try:
                        if 'http' in path:
                            # Web app
                            webbrowser.open(path)
                            self.speak(f"Opening {app_name} in your browser")
                            app_found = True
                            break
                        else:
                            # Local app
                            expanded_path = os.path.expandvars(path)
                            if os.path.exists(expanded_path):
                                subprocess.Popen([expanded_path])
                                self.speak(f"Opening {app_name}")
                                app_found = True
                                break
                            else:
                                # Try with shell=True as fallback
                                try:
                                    subprocess.Popen([path], shell=True)
                                    self.speak(f"Opening {app_name}")
                                    app_found = True
                                    break
                                except:
                                    continue
                    except Exception as e:
                        print(f"Failed to open {path}: {e}")
                        continue
                
                if app_found:
                    break
        
        if not app_found:
            # Try generic approach
            try:
                subprocess.Popen([target], shell=True)
                self.speak(f"Trying to open {target}")
            except Exception as e:
                self.speak(f"Sorry, I couldn't find {target}")

    def _handle_media_command(self, target):
        """Handle media playback commands"""
        if not target:
            self.speak("What would you like me to play?")
            return
        
        print(f"🎵 Playing media: {target}")
        
        # Try YouTube first
        if 'youtube' in target.lower() or 'video' in target.lower():
            search_terms = target.replace('youtube', '').replace('video', '').strip()
            self._play_youtube_direct(search_terms)
        elif 'spotify' in target.lower():
            search_terms = target.replace('spotify', '').strip()
            self._play_spotify_direct(search_terms)
        else:
            # Default to YouTube
            self._play_youtube_direct(target)

    def _play_youtube_direct(self, search_terms):
        """Play YouTube video directly"""
        try:
            search_url = f"https://www.youtube.com/results?search_query={search_terms.replace(' ', '+')}"
            webbrowser.open(search_url)
            
            # Wait for page to load
            time.sleep(3)
            
            # Click on first video (approximate position)
            pyautogui.click(400, 300)
            
            self.speak(f"Playing {search_terms} on YouTube")
        except Exception as e:
            print(f"YouTube playback error: {e}")
            self.speak("Sorry, I couldn't play that on YouTube")

    def _play_spotify_direct(self, search_terms):
        """Play Spotify track directly"""
        try:
            search_url = f"https://open.spotify.com/search/{search_terms.replace(' ', '%20')}"
            webbrowser.open(search_url)
            
            # Wait for page to load
            time.sleep(3)
            
            # Click on first result
            pyautogui.click(400, 300)
            
            self.speak(f"Playing {search_terms} on Spotify")
        except Exception as e:
            print(f"Spotify playback error: {e}")
            self.speak("Sorry, I couldn't play that on Spotify")

    def _handle_search_command(self, target):
        """Handle search commands"""
        if not target:
            self.speak("What would you like me to search for?")
            return
        
        print(f"🔍 Searching for: {target}")
        
        try:
            search_url = f"https://www.google.com/search?q={target.replace(' ', '+')}"
            webbrowser.open(search_url)
            self.speak(f"Searching for {target}")
        except Exception as e:
            print(f"Search error: {e}")
            self.speak("Sorry, I couldn't perform that search")

    def _handle_write_command(self, target):
        """Handle writing commands"""
        if not target:
            self.speak("What would you like me to write?")
            return
        
        print(f"✍️ Writing: {target}")
        
        def write_in_notepad():
            try:
                # Open Notepad
                subprocess.Popen(['notepad.exe'])
                time.sleep(2)
                
                # Type the text
                pyautogui.write(target)
                
                self.speak(f"I've written about {target} in Notepad")
            except Exception as e:
                print(f"Writing error: {e}")
                self.speak("Sorry, I couldn't write that")
        
        # Run in background thread
        threading.Thread(target=write_in_notepad, daemon=True).start()

    def _handle_automation_command(self, target):
        """Handle desktop automation commands"""
        if not target:
            self.speak("What would you like me to automate?")
            return
        
        print(f"🤖 Automating: {target}")
        
        target_lower = target.lower()
        
        try:
            if 'scroll' in target_lower:
                if 'down' in target_lower:
                    pyautogui.scroll(-500)
                    self.speak("Scrolled down")
                elif 'up' in target_lower:
                    pyautogui.scroll(500)
                    self.speak("Scrolled up")
                else:
                    pyautogui.scroll(-300)
                    self.speak("Scrolled down")
            
            elif 'click' in target_lower:
                pyautogui.click()
                self.speak("Clicked")
            
            elif 'like' in target_lower:
                # Try to find and click like button
                pyautogui.click(400, 500)  # Approximate position
                self.speak("Liked the post")
            
            elif 'switch' in target_lower:
                pyautogui.hotkey('alt', 'tab')
                self.speak("Switched window")
            
            else:
                self.speak("I'm not sure what automation you want")
                
        except Exception as e:
            print(f"Automation error: {e}")
            self.speak("Sorry, I couldn't perform that automation")

    def _handle_info_command(self, target):
        """Handle information requests"""
        if not target:
            self.speak("What information would you like?")
            return
        
        print(f"ℹ️ Getting info: {target}")
        
        target_lower = target.lower()
        
        try:
            if 'time' in target_lower:
                current_time = datetime.now().strftime("%I:%M %p")
                self.speak(f"The current time is {current_time}")
            
            elif 'weather' in target_lower:
                self.speak("I'll check the weather for you")
                webbrowser.open("https://www.google.com/search?q=weather")
            
            elif 'news' in target_lower:
                self.speak("I'll get the latest news for you")
                webbrowser.open("https://news.google.com")
            
            else:
                # Generic search
                search_url = f"https://www.google.com/search?q={target.replace(' ', '+')}"
                webbrowser.open(search_url)
                self.speak(f"Searching for information about {target}")
                
        except Exception as e:
            print(f"Info error: {e}")
            self.speak("Sorry, I couldn't get that information")

    def _handle_chat_command(self, target):
        """Handle conversational commands"""
        print(f"💬 Chat: {target}")
        
        responses = {
            'hello': ['Hello! How can I help you today?', 'Hi there! What would you like me to do?'],
            'how are you': ['I\'m doing great, thanks for asking!', 'I\'m functioning perfectly!'],
            'name': ['I\'m Jarvis, your AI assistant!', 'My name is Jarvis, nice to meet you!'],
            'thank you': ['You\'re welcome!', 'Glad I could help!'],
            'goodbye': ['Goodbye! Have a great day!', 'See you later!']
        }
        
        target_lower = target.lower()
        
        for key, response_list in responses.items():
            if key in target_lower:
                self.speak(random.choice(response_list))
                return
        
        # Default response
        self.speak("I'm here to help! What would you like me to do?")

    def _handle_system_command(self, target):
        """Handle system commands"""
        if not target:
            self.speak("What system command would you like?")
            return
        
        print(f"⚙️ System command: {target}")
        
        target_lower = target.lower()
        
        try:
            if 'shutdown' in target_lower:
                self.speak("Are you sure you want to shutdown?")
                # Add confirmation logic here
            
            elif 'volume' in target_lower:
                if 'up' in target_lower:
                    pyautogui.press('volumeup')
                    self.speak("Volume increased")
                elif 'down' in target_lower:
                    pyautogui.press('volumedown')
                    self.speak("Volume decreased")
                else:
                    self.speak("Volume control ready")
            
            else:
                self.speak("I'm not sure what system command you want")
                
        except Exception as e:
            print(f"System command error: {e}")
            self.speak("Sorry, I couldn't execute that system command")

    def _proactive_followup(self):
        """Ask follow-up questions and offer suggestions"""
        try:
            if AI_AVAILABLE and self.ai_services:
                # Use AI for suggestions
                suggestion = self.ai_services.smart_response("What should I ask the user next?")
                if suggestion:
                    self.speak(suggestion)
                else:
                    self._default_followup()
            else:
                self._default_followup()
        except Exception as e:
            print(f"Followup error: {e}")
            self._default_followup()

    def _default_followup(self):
        """Default follow-up questions"""
        followups = [
            "Is there anything else I can help you with?",
            "What would you like me to do next?",
            "Can I assist you with something else?",
            "Do you need help with any other tasks?",
            "What else can I do for you today?"
        ]
        self.speak(random.choice(followups))

    def run(self):
        """Run the Advanced AI Jarvis"""
        print("🚀 Starting Advanced AI Jarvis...")
        
        # Initial greeting
        greeting = """
        Hello! I'm your Advanced AI Jarvis. I can:
        • Open apps and websites
        • Play music and videos directly
        • Search the web for you
        • Write in Notepad
        • Automate desktop tasks
        • Understand Nepali commands
        • Work in the background while you do other things
        
        I'm constantly listening and ready to help!
        """
        self.speak(greeting)
        
        # Start continuous listening in background
        listener_thread = threading.Thread(target=self._continuous_listener, daemon=True)
        listener_thread.start()
        
        # Process commands
        while True:
            try:
                if not self.command_queue.empty():
                    command = self.command_queue.get()
                    
                    # Process command in background
                    command_thread = threading.Thread(
                        target=self._execute_ai_command, 
                        args=(command,), 
                        daemon=True
                    )
                    command_thread.start()
                
                time.sleep(0.1)  # Small delay to prevent CPU overuse
                
            except KeyboardInterrupt:
                print("\n👋 Shutting down Advanced AI Jarvis...")
                self.speak("Goodbye! Shutting down now.")
                break
            except Exception as e:
                print(f"❌ Main loop error: {e}")
                continue

def main():
    """Main function"""
    try:
        jarvis = AdvancedAIJarvis()
        jarvis.run()
    except Exception as e:
        print(f"❌ Jarvis initialization error: {e}")
        print("Please check your dependencies and try again.")

if __name__ == "__main__":
    main()
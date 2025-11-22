#!/usr/bin/env python3
"""
Simple Jarvis Voice Assistant - Synchronous version
This version avoids complex async operations that might cause issues
"""

import speech_recognition as sr
import pyttsx3
import threading
import time

class SimpleJarvis:
    def __init__(self):
        # Initialize speech synthesis
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 200)
        self.engine.setProperty('voice', 'english')
        
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 200
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.0
        self.recognizer.non_speaking_duration = 0.8
        
        # Initialize microphone
        self.mic = sr.Microphone()
        
        # Adjust for ambient noise once
        print("🔊 Adjusting for ambient noise...")
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✅ Microphone ready!")
    
    def speak(self, text):
        """Simple synchronous speech synthesis."""
        print(f"Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice command."""
        print("\n🎙 Listening for command... (speak now)")
        
        try:
            with self.mic as source:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)
            
            print("🎵 Audio captured, processing...")
            
            # Try English first
            try:
                command = self.recognizer.recognize_google(audio, language='en-US')
                print(f"✅ Recognized (English): {command}")
                return command.lower()
            except sr.UnknownValueError:
                # Try Nepali
                try:
                    command = self.recognizer.recognize_google(audio, language='ne-NP')
                    print(f"✅ Recognized (Nepali): {command}")
                    return command.lower()
                except sr.UnknownValueError:
                    print("❓ Could not understand audio")
                    return None
                    
        except sr.WaitTimeoutError:
            print("⏰ No command detected")
            return None
        except sr.RequestError as e:
            print(f"🌐 Speech service error: {e}")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def process_command(self, command):
        """Process voice commands."""
        try:
            if "time" in command or "समय" in command:
                from utils.time_news import get_time
                time_str = get_time()
                self.speak(f"The current time is {time_str}")
                
            elif "news" in command or "समाचार" in command:
                self.speak("Getting latest news...")
                # Add news functionality here
                
            elif "open" in command:
                self.speak("Opening application...")
                # Add app opening functionality here
                
            elif "play" in command and "youtube" in command:
                self.speak("Playing on YouTube...")
                # Add YouTube functionality here
                
            elif "generate pdf" in command or "pdf बनाउ" in command:
                self.speak("Generating PDF...")
                # Add PDF generation here
                
            elif "exit" in command or "quit" in command or "goodbye" in command:
                self.speak("Goodbye! Have a great day!")
                return False
                
            else:
                self.speak("I didn't understand that command. Please try again.")
                
        except Exception as e:
            print(f"Error processing command: {e}")
            self.speak("Sorry, there was an error processing your command.")
        
        return True
    
    def run(self):
        """Main loop."""
        self.speak("Hello! I'm Jarvis, your voice assistant. What would you like me to do?")
        
        while True:
            command = self.listen()
            
            if command:
                if not self.process_command(command):
                    break  # Exit requested
                self.speak("What else can I do for you?")
            else:
                self.speak("I didn't catch that. Please try again.")

def main():
    """Main function."""
    print("🚀 Starting Simple Jarvis...")
    
    try:
        jarvis = SimpleJarvis()
        jarvis.run()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting Jarvis: {e}")
        print("Please check your microphone and try again.")

if __name__ == "__main__":
    main() 
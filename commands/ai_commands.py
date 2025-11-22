import subprocess
import webbrowser
import os
import sys
import requests
import json
from datetime import datetime
from typing import Dict, Any, Optional
import pyautogui
import time
import threading

class AICommands:
    def __init__(self, ai_services):
        self.ai_services = ai_services
        self.command_history = []
        self.active_tasks = []
        
    def process_ai_command(self, command: str, speak_callback) -> bool:
        """Process commands using AI interpretation."""
        try:
            # Use AI to interpret the command
            interpretation = self.ai_services.smart_command_interpretation(command)
            
            print(f"🤖 AI Interpretation: {interpretation}")
            
            # Process based on AI interpretation
            if interpretation['confidence'] > 0.6:
                return self._execute_ai_interpreted_command(interpretation, command, speak_callback)
            else:
                # Fallback to traditional command processing
                return self._execute_traditional_command(command, speak_callback)
                
        except Exception as e:
            print(f"AI command processing error: {e}")
            return self._execute_traditional_command(command, speak_callback)
    
    def _execute_ai_interpreted_command(self, interpretation: Dict[str, Any], original_command: str, speak_callback) -> bool:
        """Execute command based on AI interpretation."""
        category = interpretation.get('category', 'chat')
        action = interpretation.get('action', 'conversation')
        target = interpretation.get('target', original_command)
        
        if category == 'app':
            return self._handle_app_command(target, speak_callback)
        elif category == 'media':
            return self._handle_media_command(target, speak_callback)
        elif category == 'info':
            return self._handle_info_command(target, speak_callback)
        elif category == 'system':
            return self._handle_system_command(target, speak_callback)
        elif category == 'chat':
            return self._handle_chat_command(original_command, speak_callback)
        else:
            return self._handle_chat_command(original_command, speak_callback)
    
    def _handle_app_command(self, target: str, speak_callback) -> bool:
        """Handle application opening commands."""
        try:
            # Extract app name from target
            app_name = target.strip()
            
            # Common app mappings
            app_mappings = {
                'chrome': 'chrome.exe',
                'brave': 'brave.exe',
                'firefox': 'firefox.exe',
                'edge': 'msedge.exe',
                'notepad': 'notepad.exe',
                'calculator': 'calc.exe',
                'word': 'WINWORD.EXE',
                'excel': 'EXCEL.EXE',
                'powerpoint': 'POWERPNT.EXE',
                'spotify': 'spotify.exe',
                'discord': 'Discord.exe',
                'steam': 'steam.exe'
            }
            
            # Try to find the app
            app_to_open = app_mappings.get(app_name.lower(), app_name)
            
            try:
                subprocess.Popen([app_to_open], shell=True)
                speak_callback(f"Opening {app_name} for you, friend!")
                return True
            except:
                # Try with common paths
                common_paths = [
                    f"C:\\Program Files\\{app_to_open}",
                    f"C:\\Program Files (x86)\\{app_to_open}",
                    f"C:\\Users\\{os.getenv('USERNAME')}\\AppData\\Local\\Programs\\{app_to_open}",
                    f"C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
                    f"C:\\Program Files (x86)\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
                ]
                
                for path in common_paths:
                    try:
                        subprocess.Popen([path], shell=True)
                        speak_callback(f"Opening {app_name} for you, friend!")
                        return True
                    except:
                        continue
                
                speak_callback(f"Sorry, I couldn't find {app_name}")
                return False
                
        except Exception as e:
            print(f"App command error: {e}")
            speak_callback("Sorry, I couldn't open that application")
            return False
    
    def _handle_media_command(self, target: str, speak_callback) -> bool:
        """Handle media playback commands with DIRECT auto-play functionality."""
        try:
            # Extract search terms
            search_terms = target.replace('play', '').replace('music', '').replace('song', '').replace('video', '').strip()
            
            if 'youtube' in target.lower() or 'nepali' in target.lower() or 'song' in target.lower() or 'music' in target.lower():
                # DIRECT YouTube auto-play
                speak_callback(f"Playing {search_terms} directly on YouTube for you!")
                
                # Execute in background thread for multi-tasking
                threading.Thread(target=self._play_youtube_auto, args=(search_terms,), daemon=True).start()
                return True
            else:
                # Spotify auto-play
                speak_callback(f"Playing {search_terms} on Spotify for you!")
                
                # Execute in background thread for multi-tasking
                threading.Thread(target=self._play_spotify_auto, args=(search_terms,), daemon=True).start()
                return True
            
        except Exception as e:
            print(f"Media command error: {e}")
            speak_callback("Sorry, I couldn't play that media")
            return False
    
    def _play_youtube_auto(self, search_terms: str):
        """Auto-play YouTube videos with enhanced functionality."""
        try:
            # Create direct YouTube search URL
            search_url = f"https://www.youtube.com/results?search_query={search_terms.replace(' ', '+')}"
            
            # Open in default browser
            webbrowser.open(search_url)
            
            # Wait for page to load
            time.sleep(4)
            
            # Enhanced auto-play attempts
            try:
                # Try multiple click positions for the first video
                click_positions = [
                    (400, 300),  # Common position
                    (500, 350),  # Alternative position
                    (600, 400),  # Another alternative
                    (450, 250),  # Top position
                    (550, 300),  # Middle position
                ]
                
                clicked = False
                for x, y in click_positions:
                    try:
                        pyautogui.click(x=x, y=y)
                        print(f"Clicked on video at position ({x}, {y})")
                        clicked = True
                        break
                    except:
                        continue
                
                if clicked:
                    # Wait a bit and try to press Enter to start playing
                    time.sleep(1)
                    pyautogui.press('enter')
                    
                    # Additional attempt: try spacebar to play/pause
                    time.sleep(0.5)
                    pyautogui.press('space')
                else:
                    # Fallback: try to press Tab and then Enter to navigate to first video
                    pyautogui.press('tab')
                    time.sleep(0.5)
                    pyautogui.press('enter')
                
            except Exception as e:
                print(f"YouTube auto-play error: {e}")
                
        except Exception as e:
            print(f"YouTube playback error: {e}")
    
    def _play_spotify_auto(self, search_terms: str):
        """Auto-play Spotify music with enhanced functionality."""
        try:
            # Try to open Spotify app first
            try:
                subprocess.Popen(['spotify.exe'], shell=True)
                time.sleep(2)
            except:
                pass
            
            # Open Spotify web player with search
            search_url = f"https://open.spotify.com/search/{search_terms.replace(' ', '%20')}"
            webbrowser.open(search_url)
            
            # Wait for page to load
            time.sleep(3)
            
            try:
                # Try to click on the first result
                click_positions = [
                    (400, 400),  # Common position for Spotify results
                    (500, 450),  # Alternative position
                    (600, 500),  # Another alternative
                ]
                
                for x, y in click_positions:
                    try:
                        pyautogui.click(x=x, y=y)
                        print(f"Clicked on Spotify result at position ({x}, {y})")
                        break
                    except:
                        continue
                
                # Try to press Enter to play
                time.sleep(1)
                pyautogui.press('enter')
                
            except Exception as e:
                print(f"Spotify auto-play error: {e}")
                
        except Exception as e:
            print(f"Spotify playback error: {e}")
    
    def _open_url_in_browser(self, url: str):
        """Open URL in default browser."""
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"Browser error: {e}")
    
    def _handle_info_command(self, target: str, speak_callback) -> bool:
        """Handle information requests."""
        try:
            if 'time' in target.lower():
                current_time = datetime.now().strftime("%I:%M %p")
                speak_callback(f"The current time is {current_time}, friend!")
                return True
            
            elif 'weather' in target.lower():
                # Open weather website
                webbrowser.open("https://www.google.com/search?q=weather")
                speak_callback("Opening weather information for you!")
                return True
            
            elif 'news' in target.lower():
                # Get AI-powered news summary
                self._get_ai_news(speak_callback)
                return True
            
            elif 'date' in target.lower():
                current_date = datetime.now().strftime("%B %d, %Y")
                speak_callback(f"Today is {current_date}, friend!")
                return True
            
            else:
                # Use AI to answer general questions
                ai_response = self.ai_services.smart_response(target, "User is asking for information")
                speak_callback(ai_response)
                return True
                
        except Exception as e:
            print(f"Info command error: {e}")
            speak_callback("Sorry, I couldn't get that information")
            return False
    
    def _handle_system_command(self, target: str, speak_callback) -> bool:
        """Handle system control commands."""
        try:
            if 'volume' in target.lower():
                if 'up' in target.lower():
                    pyautogui.press('volumeup')
                    speak_callback("Volume increased for you!")
                elif 'down' in target.lower():
                    pyautogui.press('volumedown')
                    speak_callback("Volume decreased for you!")
                elif 'mute' in target.lower():
                    pyautogui.press('volumemute')
                    speak_callback("Volume muted for you!")
                return True
            
            elif 'brightness' in target.lower():
                speak_callback("Brightness control requires system access")
                return True
            
            elif 'screenshot' in target.lower():
                screenshot = pyautogui.screenshot()
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                screenshot.save(filename)
                speak_callback(f"Screenshot saved as {filename} for you!")
                return True
            
            elif 'shutdown' in target.lower():
                speak_callback("Shutdown command received. Are you sure?")
                # Add confirmation logic here
                return True
            
            else:
                # Use AI for unknown system commands
                ai_response = self.ai_services.smart_response(target, "User is asking for system control")
                speak_callback(ai_response)
                return True
                
        except Exception as e:
            print(f"System command error: {e}")
            speak_callback("Sorry, I couldn't execute that system command")
            return False
    
    def _handle_chat_command(self, command: str, speak_callback) -> bool:
        """Handle chat and conversation commands."""
        try:
            # Check for specific commands first
            if 'write' in command.lower() and ('notepad' in command.lower() or 'essay' in command.lower()):
                return self._handle_notepad_writing(command, speak_callback)
            
            elif 'search' in command.lower() and ('browser' in command.lower() or 'brave' in command.lower() or 'chrome' in command.lower()):
                return self._handle_browser_search(command, speak_callback)
            
            elif 'how are you' in command.lower():
                speak_callback("I'm doing great, friend! Always ready to help you with anything!")
                return True
            
            elif 'thank you' in command.lower() or 'thanks' in command.lower():
                speak_callback("You're very welcome, friend! It's my pleasure to help!")
                return True
            
            elif 'what can you do' in command.lower() or 'help' in command.lower():
                speak_callback("I can open apps, play music directly on YouTube and Spotify, tell time, create PDFs, get news, write in notepad, search the web, and have intelligent conversations! Just ask me anything, friend!")
                return True
            
            else:
                # Use AI for general conversation
                ai_response = self.ai_services.smart_response(command, "User is having a conversation")
                speak_callback(ai_response)
                return True
                
        except Exception as e:
            print(f"Chat command error: {e}")
            speak_callback("Sorry, I couldn't process that conversation")
            return False
    
    def _handle_notepad_writing(self, command: str, speak_callback) -> bool:
        """Handle notepad writing commands with multi-tasking."""
        try:
            # Extract text to write
            text_to_write = command.replace('write', '').replace('in notepad', '').replace('on notepad', '').strip()
            
            if not text_to_write:
                speak_callback("What would you like me to write in notepad, friend?")
                return True
            
            speak_callback(f"Opening notepad and writing about {text_to_write} for you!")
            
            # Execute in background thread for multi-tasking
            def write_to_notepad():
                try:
                    # Open notepad
                    subprocess.Popen(['notepad.exe'], shell=True)
                    time.sleep(1)  # Wait for notepad to open
                    
                    # Type the text
                    pyautogui.write(text_to_write)
                    print(f"Wrote to notepad: {text_to_write}")
                    
                except Exception as e:
                    print(f"Notepad writing error: {e}")
            
            threading.Thread(target=write_to_notepad, daemon=True).start()
            return True
            
        except Exception as e:
            print(f"Notepad writing error: {e}")
            speak_callback("Sorry, I couldn't write to notepad")
            return False
    
    def _handle_browser_search(self, command: str, speak_callback) -> bool:
        """Handle browser search commands."""
        try:
            # Extract search terms
            search_terms = command.replace('search', '').replace('in browser', '').replace('in brave', '').replace('in chrome', '').strip()
            
            if not search_terms:
                speak_callback("What would you like me to search for, friend?")
                return True
            
            speak_callback(f"Searching for {search_terms} in your browser!")
            
            # Execute in background thread for multi-tasking
            def open_browser_search():
                try:
                    # Try to open Brave first, then Chrome
                    browser_paths = [
                        "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
                        "C:\\Program Files (x86)\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
                        "chrome.exe"
                    ]
                    
                    search_url = f"https://www.google.com/search?q={search_terms.replace(' ', '+')}"
                    
                    for browser_path in browser_paths:
                        try:
                            subprocess.Popen([browser_path, search_url], shell=True)
                            break
                        except:
                            continue
                    else:
                        # Fallback to default browser
                        webbrowser.open(search_url)
                        
                except Exception as e:
                    print(f"Browser search error: {e}")
            
            threading.Thread(target=open_browser_search, daemon=True).start()
            return True
            
        except Exception as e:
            print(f"Browser search error: {e}")
            speak_callback("Sorry, I couldn't perform that search")
            return False
    
    def _get_ai_news(self, speak_callback):
        """Get AI-enhanced news."""
        try:
            # Use AI to generate news summary
            ai_response = self.ai_services.smart_response("Tell me the latest news", "User is asking for news")
            speak_callback(f"Here's the latest news: {ai_response}")
        except Exception as e:
            print(f"AI news error: {e}")
            speak_callback("Sorry, I couldn't get the news right now")
    
    def _execute_traditional_command(self, command: str, speak_callback) -> bool:
        """Execute traditional command processing as fallback."""
        try:
            if "open" in command:
                speak_callback("Opening that for you, friend!")
                return True
                
            elif "play" in command:
                speak_callback("Playing that for you!")
                return True
                
            elif "time" in command:
                current_time = datetime.now().strftime("%I:%M %p")
                speak_callback(f"The time is {current_time}, friend!")
                return True
                
            elif "news" in command:
                speak_callback("Getting the latest news for you...")
                return True
                
            elif "how are you" in command:
                speak_callback("I'm doing great, friend! Always ready to help!")
                return True
                
            elif "thank you" in command or "thanks" in command:
                speak_callback("You're very welcome, friend!")
                return True
                
            else:
                # Use AI for unknown commands
                ai_response = self.ai_services.smart_response(command, "User gave an unknown command")
                speak_callback(ai_response)
                return True
                
        except Exception as e:
            print(f"Traditional command error: {e}")
            speak_callback("Sorry, I couldn't process that command")
            return False
    
    def get_ai_suggestions(self, context: str = "") -> list:
        """Get AI-powered command suggestions."""
        try:
            suggestions = [
                "Open Chrome for me",
                "Play Nepali songs on YouTube",
                "Play music on Spotify",
                "What time is it?",
                "Tell me the news",
                "Write an essay about cows in notepad",
                "Search for Python tutorials in Brave",
                "How are you doing?",
                "Take a screenshot",
                "Open Spotify"
            ]
            return suggestions
        except Exception as e:
            print(f"AI suggestions error: {e}")
            return ["Open Chrome", "Play music", "What time is it?", "Tell me the news", "Write in notepad"]
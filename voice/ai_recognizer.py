import speech_recognition as sr
import requests
import json
import os
import time
from typing import Optional, Dict, Any
import threading

class AIRecognizer:
    def __init__(self, ai_services):
        self.ai_services = ai_services
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = False
        self.recognizer.pause_threshold = 0.4
        self.recognizer.non_speaking_duration = 0.3
        self.recognizer.operation_timeout = 0.5
        
        # API keys for different services
        self.api_keys = {
            'openai': os.getenv('OPENAI_API_KEY', ''),
            'groq': os.getenv('GROQ_API_KEY', ''),
            'huggingface': os.getenv('HUGGINGFACE_API_KEY', '')
        }
        
        # Recognition history for context
        self.recognition_history = []
        self.max_history = 5
        
    def recognize_speech(self, audio_data) -> Optional[str]:
        """Recognize speech using multiple AI services with fallback."""
        try:
            # Try OpenAI Whisper first (if available)
            if self.api_keys['openai']:
                try:
                    result = self.recognizer.recognize_openai(audio_data, api_key=self.api_keys['openai'])
                    print(f"✅ OpenAI Whisper: {result}")
                    self._add_to_history(result)
                    return result.lower()
                except Exception as e:
                    print(f"OpenAI Whisper failed: {e}")
            
            # Try Groq Whisper (if available)
            if self.api_keys['groq']:
                try:
                    result = self.recognizer.recognize_groq(audio_data, api_key=self.api_keys['groq'])
                    print(f"✅ Groq Whisper: {result}")
                    self._add_to_history(result)
                    return result.lower()
                except Exception as e:
                    print(f"Groq Whisper failed: {e}")
            
            # Try Google Speech Recognition (free, requires internet)
            try:
                result = self.recognizer.recognize_google(audio_data, language='en-US')
                print(f"✅ Google Speech: {result}")
                self._add_to_history(result)
                return result.lower()
            except Exception as e:
                print(f"Google Speech failed: {e}")
            
            # Try Vosk (offline)
            try:
                result = self.recognizer.recognize_vosk(audio_data)
                print(f"✅ Vosk: {result}")
                self._add_to_history(result)
                return result.lower()
            except Exception as e:
                print(f"Vosk failed: {e}")
            
            # Try Hugging Face (if available)
            if self.api_keys['huggingface']:
                try:
                    result = self._huggingface_speech_recognition(audio_data)
                    if result:
                        print(f"✅ Hugging Face: {result}")
                        self._add_to_history(result)
                        return result.lower()
                except Exception as e:
                    print(f"Hugging Face Speech failed: {e}")
            
            return None
            
        except Exception as e:
            print(f"Speech recognition error: {e}")
            return None
    
    def _huggingface_speech_recognition(self, audio_data) -> Optional[str]:
        """Use Hugging Face for speech recognition."""
        try:
            # Convert audio to base64 or use a different approach
            # This is a simplified version - you'd need to implement proper audio conversion
            url = "https://api-inference.huggingface.co/models/openai/whisper-base"
            headers = {
                "Authorization": f"Bearer {self.api_keys['huggingface']}",
                "Content-Type": "application/json"
            }
            
            # Note: This is a placeholder - actual implementation would need proper audio handling
            # For now, we'll skip this method
            return None
            
        except Exception as e:
            print(f"Hugging Face speech recognition error: {e}")
            return None
    
    def _add_to_history(self, text: str):
        """Add recognized text to history for context."""
        self.recognition_history.append({
            'text': text,
            'timestamp': time.time()
        })
        
        # Keep only recent history
        if len(self.recognition_history) > self.max_history:
            self.recognition_history = self.recognition_history[-self.max_history:]
    
    def get_context(self) -> str:
        """Get recent recognition context for AI processing."""
        if not self.recognition_history:
            return ""
        
        recent_texts = [item['text'] for item in self.recognition_history[-3:]]
        return " ".join(recent_texts)
    
    def enhance_recognition_with_ai(self, recognized_text: str) -> str:
        """Use AI to enhance or correct recognition results."""
        try:
            if not self.ai_services.api_keys['groq'] and not self.ai_services.api_keys['huggingface']:
                return recognized_text
            
            # Use AI to improve the recognition
            prompt = f"Improve and correct this speech recognition result: '{recognized_text}'. Return only the corrected text."
            enhanced_text = self.ai_services.smart_response(prompt, "Speech recognition correction")
            
            # If AI response is reasonable, use it
            if len(enhanced_text) > len(recognized_text) * 0.5:  # Basic validation
                return enhanced_text
            else:
                return recognized_text
                
        except Exception as e:
            print(f"AI enhancement error: {e}")
            return recognized_text
    
    def smart_command_extraction(self, full_text: str) -> Dict[str, Any]:
        """Use AI to extract commands from natural speech."""
        try:
            if not self.ai_services.api_keys['groq'] and not self.ai_services.api_keys['huggingface']:
                return {
                    'command': full_text,
                    'confidence': 0.5,
                    'type': 'direct'
                }
            
            # Use AI to extract command
            prompt = f"Extract the main command from this speech: '{full_text}'. Return only the command."
            extracted_command = self.ai_services.smart_response(prompt, "Command extraction")
            
            return {
                'command': extracted_command,
                'confidence': 0.8,
                'type': 'ai_extracted'
            }
            
        except Exception as e:
            print(f"Command extraction error: {e}")
            return {
                'command': full_text,
                'confidence': 0.5,
                'type': 'direct'
            }
    
    def detect_wake_word(self, text: str) -> bool:
        """Enhanced wake word detection using AI."""
        try:
            # Basic wake word detection
            wake_words = ['jarvis', 'hey jarvis', 'okay jarvis', 'computer']
            
            text_lower = text.lower()
            for wake_word in wake_words:
                if wake_word in text_lower:
                    return True
            
            # Use AI for more sophisticated wake word detection
            if self.ai_services.api_keys['groq'] or self.ai_services.api_keys['huggingface']:
                prompt = f"Is '{text}' a wake word for an AI assistant? Answer with 'yes' or 'no'."
                response = self.ai_services.smart_response(prompt, "Wake word detection")
                
                if 'yes' in response.lower():
                    return True
            
            return False
            
        except Exception as e:
            print(f"Wake word detection error: {e}")
            # Fallback to basic detection
            return any(wake_word in text.lower() for wake_word in ['jarvis', 'hey jarvis', 'okay jarvis', 'computer'])
    
    def get_recognition_stats(self) -> Dict[str, Any]:
        """Get statistics about recognition performance."""
        return {
            'total_recognitions': len(self.recognition_history),
            'recent_recognitions': len(self.recognition_history[-5:]),
            'average_length': sum(len(item['text']) for item in self.recognition_history) / max(len(self.recognition_history), 1),
            'available_services': {
                'openai': bool(self.api_keys['openai']),
                'groq': bool(self.api_keys['groq']),
                'huggingface': bool(self.api_keys['huggingface']),
                'google': True,  # Always available
                'vosk': True     # Always available
            }
        } 
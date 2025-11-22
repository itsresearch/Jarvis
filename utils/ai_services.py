import requests
import json
import os
from typing import Optional, Dict, Any
import time
import threading
from datetime import datetime

class AIServices:
    def __init__(self):
        self.api_keys = self._load_api_keys()
        self.conversation_history = []
        self.max_history = 10
        
    def _load_api_keys(self) -> Dict[str, str]:
        """Load API keys from environment variables."""
        keys = {}
        # Free AI service API keys
        keys['huggingface'] = os.getenv('HUGGINGFACE_API_KEY', '')
        keys['groq'] = os.getenv('GROQ_API_KEY', '')
        keys['openai'] = os.getenv('OPENAI_API_KEY', '')
        return keys
    
    def smart_response(self, user_input: str, context: str = "") -> str:
        """Generate smart AI response using free services."""
        try:
            # Try Groq first (fastest, free tier)
            if self.api_keys['groq']:
                return self._groq_response(user_input, context)
            
            # Try Hugging Face (free tier)
            elif self.api_keys['huggingface']:
                return self._huggingface_response(user_input, context)
            
            # Fallback to rule-based responses
            else:
                return self._rule_based_response(user_input)
                
        except Exception as e:
            print(f"AI response error: {e}")
            return self._rule_based_response(user_input)
    
    def _groq_response(self, user_input: str, context: str = "") -> str:
        """Generate response using Groq API (free tier)."""
        try:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_keys['groq']}",
                "Content-Type": "application/json"
            }
            
            # Build conversation context
            messages = [
                {"role": "system", "content": "You are Jarvis, a helpful AI assistant. Be concise, friendly, and helpful. Respond in a natural conversational way."},
            ]
            
            # Add conversation history
            for msg in self.conversation_history[-4:]:  # Last 4 messages
                messages.append(msg)
            
            # Add current context and input
            if context:
                messages.append({"role": "system", "content": f"Context: {context}"})
            
            messages.append({"role": "user", "content": user_input})
            
            data = {
                "model": "llama3-8b-8192",  # Free model
                "messages": messages,
                "max_tokens": 150,
                "temperature": 0.7
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result['choices'][0]['message']['content'].strip()
                
                # Update conversation history
                self.conversation_history.append({"role": "user", "content": user_input})
                self.conversation_history.append({"role": "assistant", "content": ai_response})
                
                # Keep history manageable
                if len(self.conversation_history) > self.max_history:
                    self.conversation_history = self.conversation_history[-self.max_history:]
                
                return ai_response
            else:
                raise Exception(f"Groq API error: {response.status_code}")
                
        except Exception as e:
            print(f"Groq API error: {e}")
            raise
    
    def _huggingface_response(self, user_input: str, context: str = "") -> str:
        """Generate response using Hugging Face Inference API (free tier)."""
        try:
            url = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium"
            headers = {
                "Authorization": f"Bearer {self.api_keys['huggingface']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "inputs": f"User: {user_input}\nJarvis:",
                "parameters": {
                    "max_length": 100,
                    "temperature": 0.7,
                    "do_sample": True
                }
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=15)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    ai_response = result[0]['generated_text'].split("Jarvis:")[-1].strip()
                    return ai_response if ai_response else "I understand. How can I help you?"
                else:
                    raise Exception("Invalid response format")
            else:
                raise Exception(f"Hugging Face API error: {response.status_code}")
                
        except Exception as e:
            print(f"Hugging Face API error: {e}")
            raise
    
    def _rule_based_response(self, user_input: str) -> str:
        """Fallback rule-based responses when AI services are unavailable."""
        input_lower = user_input.lower()
        
        # Greeting responses
        if any(word in input_lower for word in ["hello", "hi", "hey"]):
            return "Hello! I'm Jarvis, your AI assistant. How can I help you today?"
        
        # Time-related
        elif "time" in input_lower:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        
        # Weather-related
        elif "weather" in input_lower:
            return "I can't check the weather right now, but you can ask me to open a weather app!"
        
        # Help responses
        elif any(word in input_lower for word in ["help", "what can you do", "capabilities"]):
            return "I can help you with opening apps, playing music, getting news, creating documents, and answering questions!"
        
        # Thank you responses
        elif any(word in input_lower for word in ["thank", "thanks"]):
            return "You're welcome! I'm happy to help."
        
        # Goodbye responses
        elif any(word in input_lower for word in ["bye", "goodbye", "exit", "quit"]):
            return "Goodbye! Have a great day!"
        
        # Default response
        else:
            return "I understand. How can I assist you with that?"
    
    def summarize_text(self, text: str) -> str:
        """Summarize text using AI."""
        try:
            if self.api_keys['groq']:
                return self._groq_summarize(text)
            elif self.api_keys['huggingface']:
                return self._huggingface_summarize(text)
            else:
                # Simple rule-based summarization
                sentences = text.split('.')
                if len(sentences) > 3:
                    return '. '.join(sentences[:2]) + '.'
                return text
        except Exception as e:
            print(f"Summarization error: {e}")
            return text[:100] + "..." if len(text) > 100 else text
    
    def _groq_summarize(self, text: str) -> str:
        """Summarize using Groq API."""
        try:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_keys['groq']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "llama3-8b-8192",
                "messages": [
                    {"role": "system", "content": "Summarize the following text in 1-2 sentences:"},
                    {"role": "user", "content": text}
                ],
                "max_tokens": 100,
                "temperature": 0.3
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                raise Exception(f"Groq API error: {response.status_code}")
                
        except Exception as e:
            print(f"Groq summarization error: {e}")
            raise
    
    def _huggingface_summarize(self, text: str) -> str:
        """Summarize using Hugging Face API."""
        try:
            url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
            headers = {
                "Authorization": f"Bearer {self.api_keys['huggingface']}",
                "Content-Type": "application/json"
            }
            
            data = {"inputs": text}
            response = requests.post(url, headers=headers, json=data, timeout=15)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['summary_text']
                else:
                    raise Exception("Invalid response format")
            else:
                raise Exception(f"Hugging Face API error: {response.status_code}")
                
        except Exception as e:
            print(f"Hugging Face summarization error: {e}")
            raise
    
    def translate_text(self, text: str, target_language: str = "en") -> str:
        """Translate text using AI."""
        try:
            if self.api_keys['groq']:
                return self._groq_translate(text, target_language)
            elif self.api_keys['huggingface']:
                return self._huggingface_translate(text, target_language)
            else:
                return text  # No translation available
        except Exception as e:
            print(f"Translation error: {e}")
            return text
    
    def _groq_translate(self, text: str, target_language: str) -> str:
        """Translate using Groq API."""
        try:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_keys['groq']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "llama3-8b-8192",
                "messages": [
                    {"role": "system", "content": f"Translate the following text to {target_language}. Only return the translation:"},
                    {"role": "user", "content": text}
                ],
                "max_tokens": 100,
                "temperature": 0.3
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                raise Exception(f"Groq API error: {response.status_code}")
                
        except Exception as e:
            print(f"Groq translation error: {e}")
            raise
    
    def _huggingface_translate(self, text: str, target_language: str) -> str:
        """Translate using Hugging Face API."""
        try:
            # Use a multilingual model
            model_name = "Helsinki-NLP/opus-mt-en-" + target_language if target_language != "en" else "Helsinki-NLP/opus-mt-mul-en"
            
            url = f"https://api-inference.huggingface.co/models/{model_name}"
            headers = {
                "Authorization": f"Bearer {self.api_keys['huggingface']}",
                "Content-Type": "application/json"
            }
            
            data = {"inputs": text}
            response = requests.post(url, headers=headers, json=data, timeout=15)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0]['translation_text']
                else:
                    raise Exception("Invalid response format")
            else:
                raise Exception(f"Hugging Face API error: {response.status_code}")
                
        except Exception as e:
            print(f"Hugging Face translation error: {e}")
            raise
    
    def smart_command_interpretation(self, command: str) -> Dict[str, Any]:
        """Use AI to interpret and categorize commands."""
        try:
            if self.api_keys['groq']:
                return self._groq_command_interpretation(command)
            else:
                return self._rule_based_command_interpretation(command)
        except Exception as e:
            print(f"Command interpretation error: {e}")
            return self._rule_based_command_interpretation(command)
    
    def _groq_command_interpretation(self, command: str) -> Dict[str, Any]:
        """Use Groq to interpret commands."""
        try:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_keys['groq']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "llama3-8b-8192",
                "messages": [
                    {"role": "system", "content": "Analyze this command and return a JSON with: category (app, media, info, system, chat), action (what to do), target (what to act on), confidence (0-1). Categories: app=open applications, media=play music/videos, info=get information, system=system commands, chat=conversation."},
                    {"role": "user", "content": command}
                ],
                "max_tokens": 100,
                "temperature": 0.3
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                response_text = result['choices'][0]['message']['content'].strip()
                
                # Try to parse JSON response
                try:
                    return json.loads(response_text)
                except:
                    # Fallback to rule-based
                    return self._rule_based_command_interpretation(command)
            else:
                raise Exception(f"Groq API error: {response.status_code}")
                
        except Exception as e:
            print(f"Groq command interpretation error: {e}")
            return self._rule_based_command_interpretation(command)
    
    def _rule_based_command_interpretation(self, command: str) -> Dict[str, Any]:
        """Rule-based command interpretation."""
        command_lower = command.lower()
        
        # App commands
        if any(word in command_lower for word in ["open", "launch", "start"]):
            return {
                "category": "app",
                "action": "open",
                "target": command_lower.replace("open", "").replace("launch", "").replace("start", "").strip(),
                "confidence": 0.8
            }
        
        # Media commands
        elif any(word in command_lower for word in ["play", "music", "song", "video", "youtube"]):
            return {
                "category": "media",
                "action": "play",
                "target": command_lower,
                "confidence": 0.7
            }
        
        # Info commands
        elif any(word in command_lower for word in ["time", "weather", "news", "information"]):
            return {
                "category": "info",
                "action": "get_info",
                "target": command_lower,
                "confidence": 0.8
            }
        
        # System commands
        elif any(word in command_lower for word in ["shutdown", "restart", "volume", "brightness"]):
            return {
                "category": "system",
                "action": "system_command",
                "target": command_lower,
                "confidence": 0.6
            }
        
        # Chat commands
        else:
            return {
                "category": "chat",
                "action": "conversation",
                "target": command_lower,
                "confidence": 0.5
            } 
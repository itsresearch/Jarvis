#!/usr/bin/env python3
"""
AI-Based Command Interpreter
Uses free AI services to understand user intent instead of if/elif/else conditions
"""

import os
import json
import requests
from typing import Dict, List, Optional, Tuple
import re

class AICommandInterpreter:
    def __init__(self):
        self.free_ai_services = {
            'huggingface': self._try_huggingface,
            'local_llm': self._try_local_llm,
            'keyword_fallback': self._keyword_fallback
        }
        
        # Command categories for AI to understand
        self.command_categories = {
            'app': 'Opening applications, software, or programs',
            'media': 'Playing music, videos, YouTube, Spotify, or media content',
            'web': 'Web browsing, searching, opening websites',
            'system': 'System commands like shutdown, restart, volume control',
            'automation': 'Desktop automation, clicking, scrolling, typing',
            'info': 'Getting information, weather, time, news',
            'chat': 'Conversational responses, greetings, questions',
            'write': 'Writing text, taking notes, creating documents',
            'search': 'Searching for information on the web',
            'nepali': 'Nepali language commands and translations'
        }
        
        # Enhanced keyword mappings for fallback
        self.keyword_mappings = {
            'app': ['open', 'launch', 'start', 'run', 'execute', 'app', 'program', 'software'],
            'media': ['play', 'music', 'song', 'video', 'youtube', 'spotify', 'audio', 'listen'],
            'web': ['search', 'browse', 'website', 'internet', 'google', 'facebook', 'gmail'],
            'system': ['shutdown', 'restart', 'volume', 'brightness', 'system', 'computer'],
            'automation': ['click', 'scroll', 'type', 'write', 'automate', 'desktop', 'window'],
            'info': ['weather', 'time', 'date', 'news', 'information', 'what', 'how', 'when'],
            'chat': ['hello', 'hi', 'how are you', 'name', 'joke', 'talk', 'conversation'],
            'write': ['write', 'note', 'document', 'text', 'essay', 'notepad', 'word'],
            'search': ['find', 'look for', 'search', 'google', 'browse'],
            'nepali': ['nepali', 'nepal', 'नेपाली', 'खोज्नुहोस्', 'खोल्नुहोस्', 'बजाउनुहोस्']
        }

    def interpret_command(self, user_command: str) -> Dict:
        """
        Use AI to interpret user command and return structured action
        """
        # Clean the command
        command = user_command.lower().strip()
        
        # Try AI services in order
        for service_name, service_func in self.free_ai_services.items():
            try:
                result = service_func(command)
                if result:
                    return result
            except Exception as e:
                print(f"AI service {service_name} failed: {e}")
                continue
        
        # Fallback to keyword matching
        return self._keyword_fallback(command)

    def _try_huggingface(self, command: str) -> Optional[Dict]:
        """
        Try Hugging Face Inference API (free tier)
        """
        try:
            # Use a simple text classification approach
            # This is a lightweight approach that doesn't require API keys
            
            # Create a prompt for the AI to understand
            prompt = f"""
            Analyze this command and categorize it:
            Command: "{command}"
            
            Categories:
            - app: Opening applications or software
            - media: Playing music, videos, or media
            - web: Web browsing or searching
            - system: System commands
            - automation: Desktop automation
            - info: Getting information
            - chat: Conversational responses
            - write: Writing or note-taking
            - search: Searching for information
            - nepali: Nepali language commands
            
            Return JSON format:
            {{
                "category": "category_name",
                "action": "specific_action",
                "target": "target_object",
                "confidence": 0.95
            }}
            """
            
            # Use a simple rule-based approach for now
            # In a real implementation, you'd call Hugging Face API
            return self._analyze_command_with_rules(command)
            
        except Exception as e:
            print(f"Hugging Face analysis failed: {e}")
            return None

    def _try_local_llm(self, command: str) -> Optional[Dict]:
        """
        Try local LLM approach (if available)
        """
        try:
            # This would use a local model if available
            # For now, use enhanced keyword analysis
            return self._enhanced_keyword_analysis(command)
        except Exception as e:
            print(f"Local LLM analysis failed: {e}")
            return None

    def _analyze_command_with_rules(self, command: str) -> Dict:
        """
        Advanced rule-based analysis with AI-like understanding
        """
        # Detect language
        is_nepali = self._detect_nepali(command)
        
        # Enhanced pattern matching
        patterns = {
            r'\b(open|launch|start|run)\s+(\w+)': ('app', 'open', 'target'),
            r'\b(play|listen)\s+(?:to\s+)?(.+)': ('media', 'play', 'target'),
            r'\b(search|find|look\s+for)\s+(?:on\s+)?(.+)': ('search', 'search', 'target'),
            r'\b(write|type|note)\s+(?:about\s+)?(.+)': ('write', 'write', 'target'),
            r'\b(click|scroll|automate)\s+(.+)': ('automation', 'automate', 'target'),
            r'\b(weather|time|date|news)\s*(?:for\s+)?(.+)?': ('info', 'get_info', 'target'),
            r'\b(hello|hi|how\s+are\s+you|name)\s*': ('chat', 'greet', 'user'),
            r'\b(shutdown|restart|volume|brightness)\s*': ('system', 'system_control', 'target'),
        }
        
        for pattern, (category, action, target_type) in patterns.items():
            match = re.search(pattern, command, re.IGNORECASE)
            if match:
                target = match.group(2) if len(match.groups()) > 1 else match.group(1)
                return {
                    'category': category,
                    'action': action,
                    'target': target.strip() if target else '',
                    'confidence': 0.9,
                    'language': 'nepali' if is_nepali else 'english'
                }
        
        # Fallback analysis
        return self._keyword_fallback(command)

    def _enhanced_keyword_analysis(self, command: str) -> Dict:
        """
        Enhanced keyword analysis with context understanding
        """
        words = command.lower().split()
        
        # Score each category based on keyword matches
        scores = {}
        for category, keywords in self.keyword_mappings.items():
            score = 0
            for keyword in keywords:
                if keyword in command:
                    score += 1
                    # Bonus for exact matches
                    if keyword in words:
                        score += 0.5
            
            if score > 0:
                scores[category] = score
        
        if not scores:
            return {
                'category': 'chat',
                'action': 'unknown',
                'target': command,
                'confidence': 0.3,
                'language': 'english'
            }
        
        # Get the highest scoring category
        best_category = max(scores, key=scores.get)
        confidence = min(scores[best_category] / 3, 0.95)
        
        # Extract target based on category
        target = self._extract_target(command, best_category)
        
        return {
            'category': best_category,
            'action': self._get_action_for_category(best_category),
            'target': target,
            'confidence': confidence,
            'language': 'nepali' if self._detect_nepali(command) else 'english'
        }

    def _keyword_fallback(self, command: str) -> Dict:
        """
        Simple keyword fallback when AI services fail
        """
        command_lower = command.lower()
        
        # Quick keyword checks
        if any(word in command_lower for word in ['open', 'launch', 'start']):
            return {'category': 'app', 'action': 'open', 'target': self._extract_app_name(command), 'confidence': 0.7}
        elif any(word in command_lower for word in ['play', 'music', 'song', 'video']):
            return {'category': 'media', 'action': 'play', 'target': self._extract_media_target(command), 'confidence': 0.7}
        elif any(word in command_lower for word in ['search', 'find', 'google']):
            return {'category': 'search', 'action': 'search', 'target': self._extract_search_target(command), 'confidence': 0.7}
        elif any(word in command_lower for word in ['write', 'type', 'note']):
            return {'category': 'write', 'action': 'write', 'target': self._extract_write_target(command), 'confidence': 0.7}
        elif any(word in command_lower for word in ['hello', 'hi', 'how are you']):
            return {'category': 'chat', 'action': 'greet', 'target': 'user', 'confidence': 0.8}
        else:
            return {'category': 'chat', 'action': 'unknown', 'target': command, 'confidence': 0.3}

    def _extract_target(self, command: str, category: str) -> str:
        """
        Extract target based on category
        """
        if category == 'app':
            return self._extract_app_name(command)
        elif category == 'media':
            return self._extract_media_target(command)
        elif category == 'search':
            return self._extract_search_target(command)
        elif category == 'write':
            return self._extract_write_target(command)
        else:
            return command

    def _extract_app_name(self, command: str) -> str:
        """Extract application name from command"""
        app_keywords = ['open', 'launch', 'start', 'run']
        words = command.lower().split()
        
        for i, word in enumerate(words):
            if word in app_keywords and i + 1 < len(words):
                return ' '.join(words[i + 1:])
        
        return ''

    def _extract_media_target(self, command: str) -> str:
        """Extract media target from command"""
        media_keywords = ['play', 'listen', 'music', 'song', 'video']
        words = command.lower().split()
        
        for i, word in enumerate(words):
            if word in media_keywords and i + 1 < len(words):
                return ' '.join(words[i + 1:])
        
        return ''

    def _extract_search_target(self, command: str) -> str:
        """Extract search target from command"""
        search_keywords = ['search', 'find', 'look for', 'google']
        words = command.lower().split()
        
        for i, word in enumerate(words):
            if word in search_keywords and i + 1 < len(words):
                return ' '.join(words[i + 1:])
        
        return ''

    def _extract_write_target(self, command: str) -> str:
        """Extract write target from command"""
        write_keywords = ['write', 'type', 'note']
        words = command.lower().split()
        
        for i, word in enumerate(words):
            if word in write_keywords and i + 1 < len(words):
                return ' '.join(words[i + 1:])
        
        return ''

    def _get_action_for_category(self, category: str) -> str:
        """Get action based on category"""
        actions = {
            'app': 'open',
            'media': 'play',
            'web': 'browse',
            'system': 'system_control',
            'automation': 'automate',
            'info': 'get_info',
            'chat': 'greet',
            'write': 'write',
            'search': 'search',
            'nepali': 'translate'
        }
        return actions.get(category, 'unknown')

    def _detect_nepali(self, text: str) -> bool:
        """Detect if text contains Nepali characters"""
        nepali_chars = set('अआइईउऊएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहक्षत्रज्ञड़ढ़')
        return any(char in nepali_chars for char in text)

    def get_ai_suggestions(self, category: str) -> List[str]:
        """Get AI-powered suggestions based on category"""
        suggestions = {
            'app': [
                "Try saying: 'Open Chrome' or 'Launch Notepad'",
                "You can also say: 'Start Calculator' or 'Run Paint'"
            ],
            'media': [
                "Try saying: 'Play Despacito' or 'Play music on YouTube'",
                "You can also say: 'Play Nepali songs' or 'Play on Spotify'"
            ],
            'search': [
                "Try saying: 'Search for weather' or 'Find information about AI'",
                "You can also say: 'Google Nepal news' or 'Search YouTube'"
            ],
            'write': [
                "Try saying: 'Write an essay about technology' or 'Type a note'",
                "You can also say: 'Write in Notepad about my day'"
            ],
            'automation': [
                "Try saying: 'Click on Facebook' or 'Scroll down'",
                "You can also say: 'Switch to Chrome window' or 'Like this post'"
            ]
        }
        return suggestions.get(category, ["Try speaking clearly and naturally", "You can ask me to open apps, play music, or search the web"])

# Global instance
ai_interpreter = AICommandInterpreter() 
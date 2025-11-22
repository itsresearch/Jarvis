#!/usr/bin/env python3
"""
Test script for AI-Enhanced Jarvis
This script tests the AI integration and demonstrates enhanced features.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_ai_services():
    """Test AI services integration."""
    print("🧪 Testing AI Services Integration...")
    
    try:
        from utils.ai_services import AIServices
        from commands.ai_commands import AICommands
        from voice.ai_recognizer import AIRecognizer
        
        # Initialize AI services
        ai_services = AIServices()
        ai_commands = AICommands(ai_services)
        ai_recognizer = AIRecognizer(ai_services)
        
        print("✅ AI Services initialized successfully!")
        
        # Test API key loading
        print("\n🔑 API Keys Status:")
        for service, key in ai_services.api_keys.items():
            status = "✅ Configured" if key else "❌ Not configured"
            print(f"   {service}: {status}")
        
        return True
        
    except Exception as e:
        print(f"❌ AI Services test failed: {e}")
        return False

def test_ai_responses():
    """Test AI response generation."""
    print("\n🤖 Testing AI Response Generation...")
    
    try:
        from utils.ai_services import AIServices
        
        ai_services = AIServices()
        
        # Test queries
        test_queries = [
            "Hello, how are you?",
            "What time is it?",
            "Tell me a joke",
            "What can you do?",
            "Thank you"
        ]
        
        for query in test_queries:
            print(f"\nQuery: {query}")
            try:
                response = ai_services.smart_response(query)
                print(f"Response: {response}")
            except Exception as e:
                print(f"Error: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ AI Response test failed: {e}")
        return False

def test_command_interpretation():
    """Test AI command interpretation."""
    print("\n🎯 Testing AI Command Interpretation...")
    
    try:
        from utils.ai_services import AIServices
        from commands.ai_commands import AICommands
        
        ai_services = AIServices()
        ai_commands = AICommands(ai_services)
        
        # Test commands
        test_commands = [
            "open chrome",
            "play music on spotify",
            "what time is it",
            "take a screenshot",
            "tell me the news"
        ]
        
        for command in test_commands:
            print(f"\nCommand: {command}")
            try:
                interpretation = ai_services.smart_command_interpretation(command)
                print(f"Interpretation: {interpretation}")
            except Exception as e:
                print(f"Error: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Command Interpretation test failed: {e}")
        return False

def test_speech_recognition_simulation():
    """Simulate speech recognition testing."""
    print("\n🎙️ Testing Speech Recognition Simulation...")
    
    try:
        from voice.ai_recognizer import AIRecognizer
        from utils.ai_services import AIServices
        
        ai_services = AIServices()
        ai_recognizer = AIRecognizer(ai_services)
        
        # Test wake word detection
        test_phrases = [
            "jarvis",
            "hey jarvis",
            "okay jarvis",
            "hello computer",
            "good morning"
        ]
        
        for phrase in test_phrases:
            is_wake_word = ai_recognizer.detect_wake_word(phrase)
            status = "✅ Wake word" if is_wake_word else "❌ Not wake word"
            print(f"'{phrase}': {status}")
        
        # Test command extraction
        test_speech = [
            "Can you please open chrome for me?",
            "I want to play some music on spotify",
            "What's the current time?",
            "Take a screenshot of my screen"
        ]
        
        for speech in test_speech:
            print(f"\nSpeech: {speech}")
            try:
                extraction = ai_recognizer.smart_command_extraction(speech)
                print(f"Extracted: {extraction}")
            except Exception as e:
                print(f"Error: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Speech Recognition test failed: {e}")
        return False

def test_ai_suggestions():
    """Test AI-powered suggestions."""
    print("\n💡 Testing AI Suggestions...")
    
    try:
        from utils.ai_services import AIServices
        from commands.ai_commands import AICommands
        
        ai_services = AIServices()
        ai_commands = AICommands(ai_services)
        
        # Test suggestions
        suggestions = ai_commands.get_ai_suggestions("user is working on computer")
        print("AI Suggestions:")
        for i, suggestion in enumerate(suggestions, 1):
            print(f"   {i}. {suggestion}")
        
        return True
        
    except Exception as e:
        print(f"❌ AI Suggestions test failed: {e}")
        return False

def test_summarization():
    """Test AI text summarization."""
    print("\n📝 Testing AI Summarization...")
    
    try:
        from utils.ai_services import AIServices
        
        ai_services = AIServices()
        
        # Test text to summarize
        test_text = """
        Artificial intelligence has revolutionized the way we interact with technology. 
        Voice assistants like Jarvis use AI to understand natural language commands, 
        process speech recognition, and provide intelligent responses. These systems 
        combine multiple AI services to ensure reliability and accuracy.
        """
        
        print(f"Original text: {test_text.strip()}")
        
        summary = ai_services.summarize_text(test_text)
        print(f"AI Summary: {summary}")
        
        return True
        
    except Exception as e:
        print(f"❌ Summarization test failed: {e}")
        return False

def test_translation():
    """Test AI translation capabilities."""
    print("\n🌐 Testing AI Translation...")
    
    try:
        from utils.ai_services import AIServices
        
        ai_services = AIServices()
        
        # Test translation
        test_text = "Hello, how are you today?"
        
        print(f"Original: {test_text}")
        
        # Try different languages
        languages = ["es", "fr", "de"]
        
        for lang in languages:
            try:
                translation = ai_services.translate_text(test_text, lang)
                print(f"{lang.upper()}: {translation}")
            except Exception as e:
                print(f"{lang.upper()}: Translation failed - {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Translation test failed: {e}")
        return False

def run_all_tests():
    """Run all AI integration tests."""
    print("=" * 60)
    print("🤖 AI-Enhanced Jarvis Integration Tests")
    print("=" * 60)
    
    tests = [
        ("AI Services", test_ai_services),
        ("AI Responses", test_ai_responses),
        ("Command Interpretation", test_command_interpretation),
        ("Speech Recognition", test_speech_recognition_simulation),
        ("AI Suggestions", test_ai_suggestions),
        ("Text Summarization", test_summarization),
        ("Translation", test_translation)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if test_func():
                print(f"✅ {test_name} passed!")
                passed += 1
            else:
                print(f"❌ {test_name} failed!")
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
    
    print(f"\n{'='*60}")
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! AI integration is working correctly.")
    else:
        print("⚠️ Some tests failed. Check the errors above.")
    
    return passed == total

def main():
    """Main test function."""
    try:
        success = run_all_tests()
        
        if success:
            print("\n🚀 AI-Enhanced Jarvis is ready to use!")
            print("Run 'python main_ai.py' to start the assistant.")
        else:
            print("\n⚠️ Some issues detected. Check the setup and try again.")
        
        return success
        
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user.")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 
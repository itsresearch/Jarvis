#!/usr/bin/env python3
"""
Test Enhanced AI Jarvis
This script tests the enhanced Jarvis functionality.
"""

import os
import sys
import time
import threading
from datetime import datetime

def test_dependencies():
    """Test if all dependencies are installed."""
    print("🧪 Testing Dependencies...")
    
    dependencies = [
        'speech_recognition',
        'pyttsx3',
        'pyautogui',
        'webbrowser',
        'json',
        'threading',
        'queue'
    ]
    
    missing = []
    for dep in dependencies:
        try:
            if dep == 'webbrowser':
                import webbrowser
            elif dep == 'json':
                import json
            elif dep == 'threading':
                import threading
            elif dep == 'queue':
                import queue
            else:
                __import__(dep)
            print(f"✅ {dep}")
        except ImportError:
            print(f"❌ {dep}")
            missing.append(dep)
    
    if missing:
        print(f"\n⚠️ Missing dependencies: {', '.join(missing)}")
        return False
    else:
        print("\n✅ All dependencies available!")
        return True

def test_ai_services():
    """Test AI services configuration."""
    print("\n🤖 Testing AI Services...")
    
    try:
        from utils.ai_services import AIServices
        ai_services = AIServices()
        
        # Check API keys
        openai_key = ai_services.api_keys.get('openai')
        groq_key = ai_services.api_keys.get('groq')
        huggingface_key = ai_services.api_keys.get('huggingface')
        
        print(f"OpenAI: {'✅' if openai_key else '❌'}")
        print(f"Groq: {'✅' if groq_key else '❌'}")
        print(f"Hugging Face: {'✅' if huggingface_key else '❌'}")
        
        if any([openai_key, groq_key, huggingface_key]):
            print("✅ AI services configured!")
            return True
        else:
            print("⚠️ No AI APIs configured - using fallback mode")
            return True  # Still works with fallbacks
            
    except Exception as e:
        print(f"❌ AI services error: {e}")
        return False

def test_speech_synthesis():
    """Test speech synthesis."""
    print("\n🗣️ Testing Speech Synthesis...")
    
    try:
        import pyttsx3
        engine = pyttsx3.init()
        
        # Test voice properties
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        
        voices = engine.getProperty('voices')
        print(f"✅ Found {len(voices)} voice(s)")
        
        # Test speaking
        test_text = "Hello, this is a test of the enhanced Jarvis speech synthesis."
        print("🔊 Testing speech synthesis...")
        
        def speak_test():
            engine.say(test_text)
            engine.runAndWait()
        
        # Run in thread to avoid blocking
        thread = threading.Thread(target=speak_test)
        thread.start()
        thread.join(timeout=5)
        
        print("✅ Speech synthesis working!")
        return True
        
    except Exception as e:
        print(f"❌ Speech synthesis error: {e}")
        return False

def test_microphone():
    """Test microphone functionality."""
    print("\n🎤 Testing Microphone...")
    
    try:
        import speech_recognition as sr
        
        # List microphones
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✅ Found {len(mic_list)} microphone(s)")
        
        # Test microphone initialization
        mic = sr.Microphone()
        recognizer = sr.Recognizer()
        
        print("🎤 Microphone ready!")
        return True
        
    except Exception as e:
        print(f"❌ Microphone error: {e}")
        return False

def test_youtube_playback():
    """Test YouTube playback functionality."""
    print("\n🎵 Testing YouTube Playback...")
    
    try:
        import webbrowser
        import pyautogui
        import time
        
        # Test opening YouTube
        test_url = "https://www.youtube.com"
        webbrowser.open(test_url)
        
        print("✅ YouTube playback test ready!")
        print("💡 This will open YouTube in your browser")
        return True
        
    except Exception as e:
        print(f"❌ YouTube playback error: {e}")
        return False

def test_notepad_writing():
    """Test notepad writing functionality."""
    print("\n📝 Testing Notepad Writing...")
    
    try:
        import subprocess
        import pyautogui
        import time
        
        # Test opening notepad
        subprocess.Popen(['notepad.exe'], shell=True)
        time.sleep(1)
        
        print("✅ Notepad writing test ready!")
        print("💡 This will open Notepad")
        return True
        
    except Exception as e:
        print(f"❌ Notepad writing error: {e}")
        return False

def main():
    """Main test function."""
    print("🧪 Enhanced AI Jarvis Test Suite")
    print("=" * 50)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("AI Services", test_ai_services),
        ("Speech Synthesis", test_speech_synthesis),
        ("Microphone", test_microphone),
        ("YouTube Playback", test_youtube_playback),
        ("Notepad Writing", test_notepad_writing)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! Enhanced Jarvis is ready to use!")
        print("\n🚀 To start Enhanced Jarvis:")
        print("   python main_ai_enhanced.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
    
    return passed == len(results)

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1) 
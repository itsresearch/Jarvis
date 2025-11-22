#!/usr/bin/env python3
"""
Test AI Command Interpreter
Tests the new AI-based command interpretation system
"""

import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_ai_interpreter():
    """Test the AI command interpreter"""
    print("🧪 Testing AI Command Interpreter")
    print("=" * 50)
    
    try:
        from utils.ai_command_interpreter import ai_interpreter
        print("✅ AI interpreter imported successfully")
        
        # Test commands
        test_commands = [
            "open chrome",
            "play despacito",
            "search for weather",
            "write an essay about technology",
            "scroll down",
            "what time is it",
            "hello",
            "volume up",
            "खोल्नुहोस् chrome",  # Nepali command
            "बजाउनुहोस् music"   # Nepali command
        ]
        
        print("\n📝 Testing command interpretation:")
        for command in test_commands:
            try:
                result = ai_interpreter.interpret_command(command)
                print(f"\n🎯 Command: '{command}'")
                print(f"   Category: {result.get('category', 'unknown')}")
                print(f"   Action: {result.get('action', 'unknown')}")
                print(f"   Target: {result.get('target', '')}")
                print(f"   Confidence: {result.get('confidence', 0.0):.2f}")
                print(f"   Language: {result.get('language', 'english')}")
            except Exception as e:
                print(f"❌ Error interpreting '{command}': {e}")
        
        print("\n✅ AI interpreter test completed!")
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import AI interpreter: {e}")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_microphone():
    """Test microphone functionality"""
    print("\n🎤 Testing Microphone...")
    
    try:
        import speech_recognition as sr
        
        # Test microphone initialization
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        
        print("✅ Microphone initialized successfully")
        
        # Test ambient noise adjustment
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✅ Ambient noise adjustment completed")
        
        return True
        
    except Exception as e:
        print(f"❌ Microphone test failed: {e}")
        return False

def test_speech_synthesis():
    """Test speech synthesis"""
    print("\n🔊 Testing Speech Synthesis...")
    
    try:
        import pyttsx3
        
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        
        print("✅ Speech synthesis initialized")
        
        # Test speech
        test_text = "Hello, this is a test of the speech synthesis system."
        engine.say(test_text)
        engine.runAndWait()
        
        print("✅ Speech synthesis test completed")
        return True
        
    except Exception as e:
        print(f"❌ Speech synthesis test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Testing Advanced AI Jarvis Components")
    print("=" * 50)
    
    tests = [
        ("AI Command Interpreter", test_ai_interpreter),
        ("Microphone", test_microphone),
        ("Speech Synthesis", test_speech_synthesis)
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
        print("🎉 All tests passed! AI Jarvis is ready!")
        print("\n🚀 To start Advanced AI Jarvis:")
        print("   python main_ai_enhanced.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
    
    return passed == len(results)

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            exit(1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        exit(1) 
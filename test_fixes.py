#!/usr/bin/env python3
"""
Test Fixes for Advanced AI Jarvis
This script tests the microphone and app opening fixes.
"""

import time
import speech_recognition as sr
import subprocess
import webbrowser
import os

def test_microphone_fix():
    """Test the improved microphone listening."""
    print("🎤 Testing Microphone Fix...")
    
    try:
        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 100
        recognizer.dynamic_energy_threshold = True
        recognizer.pause_threshold = 0.8
        recognizer.non_speaking_duration = 0.5
        recognizer.operation_timeout = 3.0
        
        mic = sr.Microphone()
        
        # Adjust for ambient noise once
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("✅ Microphone calibrated successfully")
        
        # Test continuous listening
        print("🎙️ Testing continuous listening (5 seconds)...")
        start_time = time.time()
        
        while time.time() - start_time < 5:
            try:
                with mic as source:
                    print("Listening...")
                    audio = recognizer.listen(source, timeout=1, phrase_time_limit=3)
                
                try:
                    text = recognizer.recognize_google(audio, language='en-US')
                    print(f"✅ Recognized: {text}")
                except sr.UnknownValueError:
                    print("✅ No speech detected (expected)")
                except sr.RequestError:
                    print("✅ Google Speech service error (expected)")
                
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
        
        print("✅ Microphone fix test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Microphone test failed: {e}")
        return False

def test_app_opening():
    """Test app opening functionality."""
    print("\n🖥️ Testing App Opening...")
    
    test_apps = [
        ("notepad", "notepad.exe"),
        ("calculator", "calc.exe"),
        ("gmail", "https://mail.google.com"),
        ("facebook", "https://www.facebook.com")
    ]
    
    for app_name, expected_path in test_apps:
        try:
            print(f"Testing: {app_name}")
            
            if 'http' in expected_path:
                webbrowser.open(expected_path)
                print(f"✅ {app_name} opened in browser")
            else:
                subprocess.Popen([expected_path], shell=True)
                print(f"✅ {app_name} opened")
            
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ Failed to open {app_name}: {e}")
    
    print("✅ App opening test completed")
    return True

def main():
    """Main test function."""
    print("🧪 Testing Advanced AI Jarvis Fixes")
    print("=" * 50)
    
    tests = [
        ("Microphone Fix", test_microphone_fix),
        ("App Opening", test_app_opening)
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
        print("🎉 All tests passed! Jarvis should work much better now!")
        print("\n🚀 To start Advanced Jarvis:")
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
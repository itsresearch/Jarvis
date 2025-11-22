#!/usr/bin/env python3
"""
Diagnostic script to identify Jarvis issues
"""

import asyncio
import speech_recognition as sr
import pyaudio
import pyttsx3
import sys

def test_pyaudio():
    """Test PyAudio installation and microphone access."""
    print("🔍 Testing PyAudio...")
    try:
        pa = pyaudio.PyAudio()
        info = pa.get_host_api_info_by_index(0)
        numdevices = info.get('deviceCount')
        
        print(f"✅ PyAudio working. Found {numdevices} devices:")
        
        input_devices = []
        for i in range(0, numdevices):
            device_info = pa.get_device_info_by_host_api_device_index(0, i)
            if device_info.get('maxInputChannels') > 0:
                input_devices.append(i)
                print(f"  📱 Input Device {i}: {device_info.get('name')}")
        
        pa.terminate()
        return len(input_devices) > 0
    except Exception as e:
        print(f"❌ PyAudio test failed: {e}")
        return False

def test_speech_recognition():
    """Test speech recognition library."""
    print("\n🔍 Testing Speech Recognition...")
    try:
        recognizer = sr.Recognizer()
        print("✅ Speech Recognition library working")
        return True
    except Exception as e:
        print(f"❌ Speech Recognition test failed: {e}")
        return False

def test_microphone_access():
    """Test microphone access."""
    print("\n🔍 Testing Microphone Access...")
    try:
        mic = sr.Microphone()
        print("✅ Microphone object created")
        
        with mic as source:
            print("✅ Microphone context working")
            recognizer = sr.Recognizer()
            print("🔊 Testing ambient noise adjustment...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✅ Ambient noise adjustment successful")
        
        return True
    except Exception as e:
        print(f"❌ Microphone access failed: {e}")
        return False

def test_speech_synthesis():
    """Test speech synthesis."""
    print("\n🔍 Testing Speech Synthesis...")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 200)
        print("✅ Speech synthesis engine initialized")
        
        # Test speaking
        engine.say("Test")
        engine.runAndWait()
        print("✅ Speech synthesis working")
        return True
    except Exception as e:
        print(f"❌ Speech synthesis failed: {e}")
        return False

def test_google_speech_api():
    """Test Google Speech API connection."""
    print("\n🔍 Testing Google Speech API...")
    try:
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎙 Say something for 3 seconds...")
            
            try:
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
                print("✅ Audio captured successfully")
                
                # Try to recognize (this will test internet connection)
                text = recognizer.recognize_google(audio, language='en-US')
                print(f"✅ Google Speech API working. Recognized: {text}")
                return True
                
            except sr.WaitTimeoutError:
                print("⏰ No audio detected (this is normal if you didn't speak)")
                return True
            except sr.UnknownValueError:
                print("❓ Audio captured but couldn't be recognized")
                return True
            except sr.RequestError as e:
                print(f"🌐 Google Speech API error: {e}")
                return False
                
    except Exception as e:
        print(f"❌ Google Speech API test failed: {e}")
        return False

async def run_diagnostics():
    """Run all diagnostics."""
    print("🚀 Starting Jarvis Diagnostics...")
    print("=" * 50)
    
    tests = [
        ("PyAudio", test_pyaudio),
        ("Speech Recognition", test_speech_recognition),
        ("Microphone Access", test_microphone_access),
        ("Speech Synthesis", test_speech_synthesis),
        ("Google Speech API", test_google_speech_api)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results[test_name] = False
    
    print("\n" + "=" * 50)
    print("📊 DIAGNOSTIC RESULTS:")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! Jarvis should work properly.")
        print("Try running: python test_jarvis.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\n🔧 Common Solutions:")
        print("1. Check microphone permissions in Windows")
        print("2. Ensure internet connection for Google Speech API")
        print("3. Try running as administrator")
        print("4. Check if antivirus is blocking microphone access")

if __name__ == "__main__":
    asyncio.run(run_diagnostics()) 
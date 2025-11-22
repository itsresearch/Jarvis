import time
import speech_recognition as sr
import pyttsx3
import threading
import os

def test_speech_synthesis():
    """Test speech synthesis speed."""
    print("🔊 Testing speech synthesis...")
    start_time = time.time()
    
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 400)
        engine.setProperty('voice', 'english')
        
        init_time = time.time() - start_time
        print(f"✅ Speech synthesis initialized in {init_time:.2f}s")
        
        # Test speaking
        speak_start = time.time()
        engine.say("Test")
        engine.runAndWait()
        speak_time = time.time() - speak_start
        print(f"✅ Speech test completed in {speak_time:.2f}s")
        
        return True
    except Exception as e:
        print(f"❌ Speech synthesis error: {e}")
        return False

def test_microphone():
    """Test microphone access."""
    print("🎤 Testing microphone...")
    start_time = time.time()
    
    try:
        mic = sr.Microphone()
        mic_time = time.time() - start_time
        print(f"✅ Microphone initialized in {mic_time:.2f}s")
        
        # Test microphone access
        with mic as source:
            recognizer = sr.Recognizer()
            recognizer.adjust_for_ambient_noise(source, duration=0.2)
            adjust_time = time.time() - start_time - mic_time
            print(f"✅ Microphone adjusted in {adjust_time:.2f}s")
        
        return True
    except Exception as e:
        print(f"❌ Microphone error: {e}")
        return False

def test_speech_recognition():
    """Test speech recognition."""
    print("🎙 Testing speech recognition...")
    start_time = time.time()
    
    try:
        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 50
        recognizer.dynamic_energy_threshold = True
        recognizer.pause_threshold = 0.3
        recognizer.non_speaking_duration = 0.2
        
        init_time = time.time() - start_time
        print(f"✅ Speech recognition initialized in {init_time:.2f}s")
        
        return True
    except Exception as e:
        print(f"❌ Speech recognition error: {e}")
        return False

def test_vosk():
    """Test Vosk model loading."""
    print("🔧 Testing Vosk model...")
    start_time = time.time()
    
    try:
        from vosk import Model, KaldiRecognizer
        
        model_path = "vosk-model-small-en-us-0.15"
        if os.path.exists(model_path):
            model_files = os.listdir(model_path)
            if any(f.endswith('.mdl') or f in ['am', 'conf', 'graph'] for f in model_files):
                model = Model(model_path)
                load_time = time.time() - start_time
                print(f"✅ Vosk model loaded in {load_time:.2f}s")
                return True
            else:
                print("❌ Vosk model files not found")
                return False
        else:
            print("❌ Vosk model folder not found")
            return False
    except Exception as e:
        print(f"❌ Vosk error: {e}")
        return False

def test_threading():
    """Test threading performance."""
    print("🧵 Testing threading...")
    start_time = time.time()
    
    try:
        def test_function():
            time.sleep(0.1)
        
        thread = threading.Thread(target=test_function, daemon=True)
        thread.start()
        thread.join()
        
        thread_time = time.time() - start_time
        print(f"✅ Threading test completed in {thread_time:.2f}s")
        return True
    except Exception as e:
        print(f"❌ Threading error: {e}")
        return False

def main():
    """Run all diagnostics."""
    print("🔍 Running speed diagnostics...")
    print("=" * 50)
    
    results = {}
    
    # Test each component
    results['speech_synthesis'] = test_speech_synthesis()
    print("-" * 30)
    
    results['microphone'] = test_microphone()
    print("-" * 30)
    
    results['speech_recognition'] = test_speech_recognition()
    print("-" * 30)
    
    results['vosk'] = test_vosk()
    print("-" * 30)
    
    results['threading'] = test_threading()
    print("-" * 30)
    
    # Summary
    print("=" * 50)
    print("📊 DIAGNOSTIC RESULTS:")
    print("=" * 50)
    
    for component, status in results.items():
        status_icon = "✅" if status else "❌"
        print(f"{status_icon} {component.replace('_', ' ').title()}")
    
    print("=" * 50)
    
    if all(results.values()):
        print("🎉 All components working! Try the instant version.")
    else:
        print("⚠️  Some components failed. Use the instant version for now.")

if __name__ == "__main__":
    main() 
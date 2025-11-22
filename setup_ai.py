#!/usr/bin/env python3
"""
Setup Script for Enhanced AI Jarvis
This script helps configure AI services and check dependencies.
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    
    dependencies = [
        "pyttsx3",
        "pywhatkit", 
        "pyautogui",
        "python-dotenv",
        "SpeechRecognition",
        "requests",
        "beautifulsoup4",
        "openai",
        "groq"
    ]
    
    for dep in dependencies:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"✅ {dep} installed")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {dep}")

def create_env_file():
    """Create .env file for API keys."""
    env_content = """# AI API Keys
# Get your API keys from:
# OpenAI: https://platform.openai.com/api-keys
# Groq: https://console.groq.com/keys
# Hugging Face: https://huggingface.co/settings/tokens

OPENAI_API_KEY=your_openai_api_key_here
GROQ_API_KEY=your_groq_api_key_here
HUGGINGFACE_API_KEY=your_huggingface_api_key_here

# Optional: Set to 'true' to enable debug mode
DEBUG=false
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created .env file")
        print("📝 Please edit .env file and add your API keys")
    else:
        print("✅ .env file already exists")

def check_microphone():
    """Check microphone availability."""
    try:
        import speech_recognition as sr
        mic_list = sr.Microphone.list_microphone_names()
        if mic_list:
            print(f"✅ Found {len(mic_list)} microphone(s)")
            return True
        else:
            print("❌ No microphones found")
            return False
    except ImportError:
        print("❌ SpeechRecognition not installed")
        return False

def check_vosk_model():
    """Check if Vosk model is available."""
    model_path = "model"
    if os.path.exists(model_path):
        print("✅ Vosk model found")
        return True
    else:
        print("⚠️ Vosk model not found")
        print("📥 Download Vosk model from: https://alphacephei.com/vosk/models")
        return False

def main():
    """Main setup function."""
    print("🤖 Enhanced AI Jarvis Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install dependencies
    install_dependencies()
    
    # Create .env file
    create_env_file()
    
    # Check microphone
    check_microphone()
    
    # Check Vosk model
    check_vosk_model()
    
    print("\n" + "=" * 50)
    print("🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your API keys")
    print("2. Run: python main_ai_enhanced.py")
    print("3. Say 'Jarvis' to wake up the assistant")
    
    print("\n💡 Tips:")
    print("- Make sure your microphone is working")
    print("- Speak clearly when giving commands")
    print("- Try commands like 'play music on YouTube' or 'open notepad'")

if __name__ == "__main__":
    main() 
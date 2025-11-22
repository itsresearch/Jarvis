#!/usr/bin/env python3
"""
Download Vosk model for offline speech recognition
"""

import os
import urllib.request
import zipfile
import sys

def download_vosk_model():
    """Download Vosk model for offline speech recognition."""
    model_name = "vosk-model-small-en-us-0.15"
    model_url = "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
    
    print("🔧 Downloading Vosk model for offline speech recognition...")
    print("This will make Jarvis much faster!")
    
    # Check if model already exists
    if os.path.exists(model_name):
        print(f"✅ Model {model_name} already exists!")
        return True
    
    try:
        # Download the model
        print(f"📥 Downloading {model_name}...")
        print("This may take a few minutes...")
        
        urllib.request.urlretrieve(model_url, f"{model_name}.zip")
        
        # Extract the model
        print("📦 Extracting model...")
        with zipfile.ZipFile(f"{model_name}.zip", 'r') as zip_ref:
            zip_ref.extractall(".")
        
        # Clean up zip file
        os.remove(f"{model_name}.zip")
        
        print(f"✅ Model {model_name} downloaded and extracted successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error downloading model: {e}")
        print("\n🔧 Manual download instructions:")
        print("1. Go to: https://alphacephei.com/vosk/models")
        print("2. Download: vosk-model-small-en-us-0.15.zip")
        print("3. Extract to your project folder")
        return False

if __name__ == "__main__":
    download_vosk_model() 
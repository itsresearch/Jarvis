#!/usr/bin/env python3
"""
Fix Vosk model structure and download if needed
"""

import os
import urllib.request
import zipfile
import shutil

def check_vosk_model():
    """Check if Vosk model is properly structured."""
    model_path = "vosk-model-small-en-us-0.15"
    
    print("🔍 Checking Vosk model structure...")
    
    if not os.path.exists(model_path):
        print("❌ Model folder not found")
        return False
    
    # Check if it's a nested folder structure
    nested_path = os.path.join(model_path, "vosk-model-small-en-us-0.15")
    if os.path.exists(nested_path):
        print("✅ Found nested structure, fixing...")
        # Move files from nested folder to main folder
        for item in os.listdir(nested_path):
            src = os.path.join(nested_path, item)
            dst = os.path.join(model_path, item)
            if os.path.isfile(src):
                shutil.move(src, dst)
            elif os.path.isdir(src):
                shutil.move(src, dst)
        # Remove empty nested folder
        os.rmdir(nested_path)
        print("✅ Fixed nested structure!")
    
    # Check for model files
    model_files = os.listdir(model_path)
    print(f"📁 Model folder contains: {model_files}")
    
    # Check for essential files
    essential_files = ['am', 'conf', 'graph', 'ivector', 'rescoring', 'rnnlm', 'phones.txt', 'words.txt']
    found_files = []
    
    for file in model_files:
        if any(essential in file for essential in essential_files):
            found_files.append(file)
    
    if found_files:
        print(f"✅ Found model files: {found_files}")
        return True
    else:
        print("❌ No model files found")
        return False

def download_vosk_model():
    """Download Vosk model if not present."""
    model_name = "vosk-model-small-en-us-0.15"
    model_url = "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
    
    print("📥 Downloading Vosk model...")
    print("This will make Jarvis much faster!")
    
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

def main():
    """Main function."""
    print("🔧 Vosk Model Fixer")
    print("=" * 40)
    
    # Check current model
    if check_vosk_model():
        print("✅ Vosk model is properly structured!")
        print("You can now use lightning_jarvis.py")
    else:
        print("❌ Vosk model needs to be downloaded")
        print("Downloading now...")
        
        if download_vosk_model():
            print("✅ Vosk model downloaded successfully!")
            print("You can now use lightning_jarvis.py")
        else:
            print("❌ Failed to download Vosk model")
            print("Please download manually and try again")

if __name__ == "__main__":
    main() 
#!/usr/bin/env python3
"""
Install Dependencies Script for Enhanced AI Jarvis
This script installs all required dependencies.
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")
        return False

def main():
    """Install all required dependencies."""
    print("📦 Installing Enhanced AI Jarvis Dependencies...")
    print("=" * 60)

    # Core dependencies
    core_packages = [
        "pyttsx3",
        "pywhatkit",
        "pyautogui",
        "python-dotenv",
        "SpeechRecognition",
        "requests",
        "beautifulsoup4"
    ]

    # AI-related packages
    ai_packages = [
        "openai",
        "groq"
    ]

    # Optional packages
    optional_packages = [
        "transformers",
        "torch",
        "numpy"
    ]

    print("\n🔧 Installing Core Dependencies...")
    core_success = 0
    for package in core_packages:
        if install_package(package):
            core_success += 1

    print(f"\n✅ Core dependencies: {core_success}/{len(core_packages)} installed")

    print("\n🤖 Installing AI Dependencies...")
    ai_success = 0
    for package in ai_packages:
        if install_package(package):
            ai_success += 1

    print(f"\n✅ AI dependencies: {ai_success}/{len(ai_packages)} installed")

    print("\n📚 Installing Optional Dependencies...")
    optional_success = 0
    for package in optional_packages:
        if install_package(package):
            optional_success += 1

    print(f"\n✅ Optional dependencies: {optional_success}/{len(optional_packages)} installed")

    print("\n" + "=" * 60)
    print("📊 Installation Summary:")
    print(f"   Core: {core_success}/{len(core_packages)}")
    print(f"   AI: {ai_success}/{len(ai_packages)}")
    print(f"   Optional: {optional_success}/{len(optional_packages)}")

    if core_success == len(core_packages):
        print("\n🎉 All core dependencies installed successfully!")
        print("🚀 You can now run the Enhanced AI Jarvis:")
        print("   python main_ai_enhanced.py")
    else:
        print("\n⚠️ Some dependencies failed to install.")
        print("Please check the errors above and try again.")

    return core_success == len(core_packages)

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nInstallation interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
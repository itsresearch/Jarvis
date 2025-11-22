# 🤖 AI-Enhanced Jarvis Voice Assistant

An intelligent voice assistant powered by multiple AI services, designed to be fast, responsive, and context-aware. This enhanced version integrates various free and paid AI services to provide a more intelligent and natural interaction experience.

## 🚀 Features

### 🤖 AI-Powered Capabilities
- **Smart Command Interpretation**: Uses AI to understand and categorize voice commands
- **Enhanced Speech Recognition**: Multiple AI services for better accuracy
- **Context-Aware Conversations**: Remembers conversation history for better responses
- **AI-Powered Responses**: Natural, intelligent responses to queries
- **Smart Summarization**: AI-powered text and news summarization
- **Translation Support**: Multi-language translation capabilities

### 🎙️ Voice Recognition
- **Multiple AI Services**: OpenAI Whisper, Groq, Hugging Face, Google Speech, Vosk
- **Offline Support**: Vosk for offline speech recognition
- **Fallback System**: Automatic fallback to free services
- **Enhanced Accuracy**: AI-powered recognition correction

### 💬 Natural Language Processing
- **Conversation Memory**: Maintains context across interactions
- **Smart Command Extraction**: Extracts commands from natural speech
- **Intent Recognition**: Understands user intent and context
- **Response Generation**: Generates contextual, helpful responses

### 🔧 System Integration
- **App Control**: Open applications with voice commands
- **Media Playback**: Control music and video playback
- **System Commands**: Volume control, screenshots, system operations
- **Information Retrieval**: Time, weather, news, and general queries

## 🛠️ Installation

### Quick Setup
```bash
# Run the AI setup script
python setup_ai.py
```

### Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file for API keys (optional)
cp .env.example .env
# Edit .env with your API keys
```

## 🔑 AI Services Configuration

### Free Services (No API Key Required)
- **Google Speech Recognition**: Free, requires internet
- **Vosk**: Free offline speech recognition
- **Rule-based Responses**: Basic fallback responses

### Enhanced Services (API Keys Recommended)
- **Groq**: Fast, free tier available - [Get API Key](https://console.groq.com/keys)
- **OpenAI**: High-quality responses - [Get API Key](https://platform.openai.com/api-keys)
- **Hugging Face**: Alternative AI services - [Get API Key](https://huggingface.co/settings/tokens)

### Environment Variables
Create a `.env` file in the project root:
```env
# OpenAI API Key (Optional)
OPENAI_API_KEY=your_openai_api_key_here

# Groq API Key (Recommended - fast and free)
GROQ_API_KEY=your_groq_api_key_here

# Hugging Face API Key (Optional)
HUGGINGFACE_API_KEY=your_huggingface_api_key_here
```

## 🚀 Usage

### Start AI-Enhanced Jarvis
```bash
python main_ai.py
```

### Start Original Jarvis
```bash
python main.py
```

### Voice Commands

#### Basic Commands
- **"Jarvis"** - Wake word to activate
- **"What time is it?"** - Get current time
- **"Tell me the news"** - Get AI-summarized news
- **"Open Chrome"** - Open applications
- **"Play music on Spotify"** - Control media playback
- **"Take a screenshot"** - System operations
- **"How are you?"** - Conversational queries

#### AI-Enhanced Features
- **Natural Conversations**: "Can you help me with my work?"
- **Context Awareness**: "What did we just talk about?"
- **Smart Suggestions**: "What can you do for me?"
- **Translation**: "Translate this to Spanish"
- **Summarization**: "Summarize this text"

## 🏗️ Architecture

### Core Components

#### 1. AI Services (`utils/ai_services.py`)
- **AIServices Class**: Manages multiple AI service integrations
- **Smart Response Generation**: Context-aware AI responses
- **Text Summarization**: AI-powered content summarization
- **Translation Services**: Multi-language support
- **Command Interpretation**: AI-powered command analysis

#### 2. AI Commands (`commands/ai_commands.py`)
- **AICommands Class**: Intelligent command processing
- **Smart Command Routing**: AI-based command categorization
- **Enhanced App Control**: Intelligent application management
- **Media Control**: Smart media playback commands
- **System Operations**: AI-enhanced system commands

#### 3. AI Recognizer (`voice/ai_recognizer.py`)
- **AIRecognizer Class**: Multi-service speech recognition
- **Recognition Enhancement**: AI-powered accuracy improvement
- **Wake Word Detection**: Intelligent wake word recognition
- **Command Extraction**: Smart command parsing
- **Context Management**: Conversation history tracking

#### 4. Main AI Jarvis (`main_ai.py`)
- **AIEnhancedJarvis Class**: Main AI-enhanced assistant
- **Multi-threaded Architecture**: Fast, responsive operation
- **AI Service Integration**: Seamless AI feature integration
- **Fallback Systems**: Robust error handling
- **Performance Optimization**: Fast response times

### AI Service Hierarchy

1. **Primary AI Services** (if API keys available)
   - Groq (fastest, free tier)
   - OpenAI (highest quality)
   - Hugging Face (alternative)

2. **Free Services** (always available)
   - Google Speech Recognition
   - Vosk (offline)

3. **Fallback Systems** (when AI services fail)
   - Rule-based responses
   - Traditional command processing

## 🔧 Configuration

### Performance Settings
```python
# Speech Recognition
energy_threshold = 300
pause_threshold = 0.4
non_speaking_duration = 0.3

# Speech Synthesis
rate = 300  # Words per minute

# AI Settings
ai_enabled = True
context_aware = True
conversation_mode = False
```

### AI Service Priority
1. **Groq** (recommended for speed)
2. **OpenAI** (recommended for quality)
3. **Hugging Face** (alternative)
4. **Google Speech** (free fallback)
5. **Vosk** (offline fallback)

## 📊 Performance

### Speed Optimizations
- **Non-blocking speech synthesis**: Doesn't block main thread
- **Background AI processing**: AI operations run in background
- **Fast wake word detection**: Optimized for responsiveness
- **Efficient command processing**: Quick command execution

### Accuracy Improvements
- **Multi-service recognition**: Multiple AI services for better accuracy
- **AI enhancement**: Corrects recognition errors
- **Context awareness**: Better understanding of user intent
- **Smart fallbacks**: Graceful degradation when services fail

## 🛠️ Troubleshooting

### Common Issues

#### Microphone Not Working
```bash
# Check microphone permissions
python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"
```

#### AI Services Not Working
```bash
# Check API keys
python setup_ai.py
```

#### Speech Recognition Issues
- Ensure internet connection for online services
- Check microphone settings
- Try different recognition services

### Debug Mode
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔮 Future Enhancements

### Planned Features
- **Local AI Models**: On-device AI processing
- **Voice Cloning**: Custom voice synthesis
- **Multi-language Support**: Enhanced translation
- **Smart Home Integration**: IoT device control
- **Calendar Integration**: Schedule management
- **Email Integration**: Email composition and reading

### AI Improvements
- **Conversation Memory**: Long-term context retention
- **Learning Capabilities**: Adaptive responses
- **Emotion Recognition**: Sentiment analysis
- **Voice Biometrics**: User identification
- **Predictive Responses**: Anticipatory assistance

## 🤝 Contributing

### Development Setup
```bash
# Clone repository
git clone <repository-url>
cd jarvis-ai

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/
```

### Adding New AI Services
1. Add service to `utils/ai_services.py`
2. Update API key loading in `AIServices.__init__()`
3. Add service to recognition pipeline in `voice/ai_recognizer.py`
4. Update documentation and setup script

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **OpenAI**: For Whisper speech recognition and GPT models
- **Groq**: For fast inference API
- **Hugging Face**: For open-source AI models
- **Google**: For free speech recognition API
- **Vosk**: For offline speech recognition

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review the documentation
- Open an issue on GitHub
- Join the community discussions

---

**Note**: This AI-enhanced version maintains full compatibility with the original Jarvis while adding intelligent features. The system works without any API keys using free services, but AI features are enhanced when API keys are provided. 
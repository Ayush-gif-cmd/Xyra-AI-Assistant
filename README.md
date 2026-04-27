# Xyra AI Assistant

Xyra AI Assistant is a modular, voice-controlled AI assistant for macOS and Windows designed to manage system tasks, control media, and provide natural human-like conversation capabilities.

## 🌟 Key Features

- **Natural Conversations**: Powered by Google Gemini AI, Xyra is capable of responding to conversational prompts naturally and fluidly, with automatic retry mechanisms to handle high server demand gracefully.
- **Media Playback**: Direct integration with YouTube to instantly search and play any song you request.
- **System Control**: Put your system to sleep, shut it down, or restart it entirely using simple voice commands.
- **Application Management**: Open or close common applications and system folders (e.g., Desktop, Downloads, Google Chrome).
- **Volume Control**: Quickly adjust system volume (increase, decrease, mute, unmute).
- **Date & Time**: Ask for the current date and time and get instant auditory feedback.

## 🏗 System Architecture

```mermaid
graph TD
    User([User Voice Command]) --> Mic[Microphone / Speech Recognition]
    Mic --> Main[Main Application Loop]
    
    Main --> UI[PyQt6 Graphical Interface]
    Main --> CMD[Command Processor]
    
    CMD --> SysCtrl[System Controller]
    CMD --> Media[PyWhatKit Media Player]
    CMD --> AI[Google Gemini AI Engine]
    
    SysCtrl --> OS[OS Actions / App Control]
    Media --> Browser[Web Browser / YouTube]
    AI --> NLP[Natural Language Response]
    
    OS --> TTS[Text-to-Speech Engine]
    NLP --> TTS
    
    TTS --> Speaker([Audio Feedback])
```

## 📋 Prerequisites

- **Python 3.10+**
- A **Google Gemini API Key** (You can get one for free from [Google AI Studio](https://aistudio.google.com/app/apikey))
- **macOS** or **Windows** Operating System

## 🚀 Installation & Setup

1. **Navigate to the project directory**:
   ```bash
   cd "Xyra AI Assistant"
   ```

2. **Set up a Python Virtual Environment**:
   It's highly recommended to use a virtual environment to manage dependencies.
   ```bash
   python3 -m venv venv
   
   # On macOS/Linux:
   source venv/bin/activate
   
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API Key**:
   - Ensure you have a `.env` file in the root of the project directory.
   - Add your Gemini API key to the file like this:
     ```env
     GEMINI_API_KEY=your_actual_api_key_here
     ```

## 🎙 Usage Guide

Start the assistant by running the main file:
```bash
python main.py
```

Once the graphical interface appears, click **"Start Listening"**, and wait for the system to adjust for ambient noise. Once it says "Listening now...", you can try saying any of the following voice commands:

### Conversational Examples
* *"Hi Xyra, how was your day?"*
* *"Tell me a short joke."*

### Media Examples
* *"Play Shape of You on YouTube"*
* *"Play some lo-fi music on YouTube"*

### System Commands
* *"What time is it?"* or *"What is today's date?"*
* *"Open Downloads"* or *"Open Google"*
* *"Increase volume"* or *"Mute volume"*
* *"Sleep system"* or *"Restart PC"*

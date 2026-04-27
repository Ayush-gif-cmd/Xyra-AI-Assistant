import pyttsx3
import speech_recognition as sr
import platform
import os

try:
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    for voice in voices:
        if "female" in voice.name.lower() or "zira" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
except Exception:
    engine = None

def speak(text):
    if platform.system() == "Darwin":
        os.system(f'say "{text}"')
    else:
        if engine:
            engine.say(text)
            engine.runAndWait()

def listen(log_callback=None):
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            if log_callback: log_callback("System: Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            if log_callback: log_callback("System: Listening now...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            if log_callback: log_callback("System: Recognizing...")
            text = recognizer.recognize_google(audio)
            return text.lower()
    except sr.WaitTimeoutError:
        if log_callback: log_callback("System: Listening timed out.")
        return ""
    except sr.UnknownValueError:
        if log_callback: log_callback("System: Could not understand audio.")
        return ""
    except sr.RequestError:
        if log_callback: log_callback("System: Network error.")
        return "error: network issue"
    except Exception as e:
        if log_callback: log_callback(f"System Error: {str(e)}")
        return ""

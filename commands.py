import os
import time
import webbrowser
import pywhatkit
from google import genai
from voice import speak
from system_control import get_time, get_date, open_application, open_folder, close_application, system_action, set_volume, adjust_volume

# Configure the Gemini API once at the module level
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_api_key_here":
    client = genai.Client(api_key=api_key)
    chat_session = client.chats.create(model='gemini-2.5-flash')
else:
    client = None
    chat_session = None

def process_command(command, log_callback=None):
    if not command:
        return
        
    def log(msg):
        if log_callback:
            log_callback(msg)

    command = command.lower()

    if "time" in command:
        current_time = get_time()
        msg = f"The current time is {current_time}"
        log(f"Assistant: {msg}")
        speak(msg)
        
    elif "date" in command:
        current_date = get_date()
        msg = f"Today's date is {current_date}"
        log(f"Assistant: {msg}")
        speak(msg)
        
    elif command.startswith("open "):
        target = command.replace("open ", "").strip()
        
        if target in ["downloads", "desktop", "documents"]:
            log(f"Assistant: Opening {target} folder")
            speak(f"Opening {target} folder")
            open_folder(target)
            return

        known_websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "facebook": "https://www.facebook.com",
            "github": "https://github.com",
            "chat gpt": "https://chatgpt.com"
        }
        
        if target in known_websites:
            log(f"Assistant: Opening {target.capitalize()}")
            speak(f"Opening {target.capitalize()}")
            webbrowser.open(known_websites[target])
            return
            
        log(f"Assistant: Attempting to open {target}")
        speak(f"Opening {target}")
        success = open_application(target)
        if not success:
            log(f"Assistant: Could not find or open {target}")
            speak(f"I could not open {target}")

    elif command.startswith("close ") or command.startswith("quit "):
        target = command.replace("close ", "").replace("quit ", "").strip()
        log(f"Assistant: Closing {target}")
        speak(f"Closing {target}")
        close_application(target)
        
    elif command.startswith("play "):
        song = command.replace("play ", "").strip()
        if song.endswith(" on youtube"):
            song = song.replace(" on youtube", "").strip()
        log(f"Assistant: Playing {song} on YouTube")
        speak(f"Playing {song} on YouTube")
        try:
            pywhatkit.playonyt(song)
        except Exception as e:
            log(f"Assistant: Could not play {song}. Error: {e}")
            speak("I encountered an error trying to play the song.")

    elif "volume" in command:
        if "increase" in command or "up" in command:
            log("Assistant: Increasing volume")
            speak("Increasing volume")
            adjust_volume("increase")
        elif "decrease" in command or "down" in command:
            log("Assistant: Decreasing volume")
            speak("Decreasing volume")
            adjust_volume("decrease")
        elif "mute" in command:
            log("Assistant: Muting volume")
            speak("Muting volume")
            adjust_volume("mute")
        elif "unmute" in command:
            log("Assistant: Unmuting volume")
            speak("Unmuting volume")
            adjust_volume("unmute")
        else:
            log("Assistant: I am not sure how to adjust the volume from that command.")
            speak("I am not sure how to adjust the volume.")

    elif "sleep" in command:
        log("Assistant: System going to sleep")
        speak("System going to sleep")
        system_action("sleep")
        
    elif "shutdown" in command:
        log("Assistant: Shutting down PC")
        speak("Shutting down PC")
        system_action("shutdown")
        
    elif "restart" in command:
        log("Assistant: Restarting PC")
        speak("Restarting PC")
        system_action("restart")
        
    else:
        # Fallback to general conversational AI if API is configured
        if chat_session:
            max_retries = 3
            success = False
            for attempt in range(max_retries):
                try:
                    if attempt == 0:
                        log("Assistant: Thinking...")
                    else:
                        log(f"Assistant: Retrying... (Attempt {attempt + 1}/{max_retries})")
                        
                    response = chat_session.send_message(
                        f"Respond briefly and naturally like a helpful AI assistant: {command}"
                    )
                    msg = response.text.replace('*', '') # Remove markdown formatting for speech
                    log(f"Assistant: {msg}")
                    speak(msg)
                    success = True
                    break
                except Exception as e:
                    log(f"Assistant Warning: API error on attempt {attempt + 1}: {e}")
                    time.sleep(2)  # Wait 2 seconds before retrying
            
            if not success:
                msg = "I'm having trouble connecting to my AI brain right now. The servers might be too busy."
                log(f"Assistant Error: Failed after {max_retries} attempts.")
                speak(msg)
        else:
            msg = "I didn't understand that command, and my conversational AI is not configured yet."
            log(f"Assistant: {msg}")
            speak(msg)

import threading
import time
import os
from dotenv import load_dotenv

# Load environment variables (like API keys) from .env file
load_dotenv()

from ui import AssistantUI
from voice import listen, speak
from commands import process_command

class AssistantApp:
    def __init__(self):
        self.listening = False
        self.ui = AssistantUI(self.toggle_listening)
        
    def toggle_listening(self, is_listening):
        self.listening = is_listening
        if self.listening:
            self.ui.log_message("System: Microphone activated.")
            threading.Thread(target=self.listening_loop, daemon=True).start()
        else:
            self.ui.log_message("System: Microphone deactivated.")
            
    def listening_loop(self):
        while self.listening:
            text = listen(self.ui.log_message)
            if text:
                if not self.listening:
                    break
                # Filter out system logs from being processed as commands
                if not text.startswith("system:") and "system error" not in text:
                    self.ui.log_message(f"You: {text}")
                    self.ui.set_status("Processing...")
                    
                    process_command(text, self.ui.log_message)
                
                if self.listening:
                    self.ui.set_status("Listening...")
            else:
                time.sleep(0.1)

if __name__ == "__main__":
    app = AssistantApp()
    app.ui.log_message("Welcome to Xyra AI Assistant.")
    app.ui.run()

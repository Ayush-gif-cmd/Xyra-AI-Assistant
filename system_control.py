import os
import subprocess
import datetime
import platform

def get_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

def get_date():
    now = datetime.datetime.now()
    return now.strftime("%B %d, %Y")

def open_application(app_name):
    if platform.system() == "Windows":
        apps = {
            "chrome": "chrome.exe",
            "notepad": "notepad.exe",
            "vs code": "code"
        }
        app_cmd = apps.get(app_name.lower(), f"{app_name}.exe")
        os.system(f"start {app_cmd}")
        return True
    elif platform.system() == "Darwin":
        mac_apps = {
            "chrome": "Google Chrome",
            "vs code": "Visual Studio Code",
            "vscode": "Visual Studio Code"
        }
        target_app = mac_apps.get(app_name.lower(), app_name)
        try:
            subprocess.Popen(["open", "-a", target_app])
            return True
        except Exception:
            return False
    return False

def open_folder(folder_name):
    paths = {
        "downloads": os.path.join(os.path.expanduser('~'), 'Downloads'),
        "desktop": os.path.join(os.path.expanduser('~'), 'Desktop'),
        "documents": os.path.join(os.path.expanduser('~'), 'Documents')
    }
    
    target_path = paths.get(folder_name.lower())
    if target_path and os.path.exists(target_path):
        if platform.system() == "Windows":
            os.startfile(target_path)
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", target_path])
        return True
    return False

def close_application(app_name):
    if platform.system() == "Windows":
        apps = {
            "chrome": "chrome.exe",
            "notepad": "notepad.exe",
            "vs code": "Code.exe"
        }
        target = apps.get(app_name.lower(), f"{app_name}.exe")
        os.system(f"taskkill /f /im {target}")
    elif platform.system() == "Darwin":
        mac_apps = {
            "chrome": "Google Chrome",
            "vs code": "Visual Studio Code",
            "vscode": "Visual Studio Code"
        }
        target_app = mac_apps.get(app_name.lower(), app_name)
        os.system(f"pkill -i '{target_app}'")

def set_volume(level):
    if platform.system() == "Darwin":
        os.system(f"osascript -e 'set volume output volume {level}'")

def adjust_volume(action):
    if platform.system() == "Darwin":
        if action == "increase":
            os.system("osascript -e 'set volume output volume ((output volume of (get volume settings)) + 15)'")
        elif action == "decrease":
            os.system("osascript -e 'set volume output volume ((output volume of (get volume settings)) - 15)'")
        elif action == "mute":
            os.system("osascript -e 'set volume with output muted'")
        elif action == "unmute":
            os.system("osascript -e 'set volume without output muted'")

def system_action(action):
    if platform.system() == "Windows":
        if action == "shutdown":
            os.system("shutdown /s /t 1")
        elif action == "restart":
            os.system("shutdown /r /t 1")
        elif action == "sleep":
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    elif platform.system() == "Darwin":
        if action == "shutdown":
            os.system("osascript -e 'tell app \"System Events\" to shut down'")
        elif action == "restart":
            os.system("osascript -e 'tell app \"System Events\" to restart'")
        elif action == "sleep":
            os.system("pmset sleepnow")

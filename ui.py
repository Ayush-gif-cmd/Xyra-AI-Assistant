import sys
import threading
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QTextEdit, QPushButton, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt, pyqtSignal, QObject
from PyQt6.QtGui import QFont

class Signals(QObject):
    log_signal = pyqtSignal(str)
    status_signal = pyqtSignal(str)

class AssistantWindow(QMainWindow):
    def __init__(self, toggle_listening_callback):
        super().__init__()
        self.setWindowTitle("Xyra AI Assistant")
        self.setFixedSize(400, 500)
        self.setStyleSheet("background-color: #2b2b2b;")
        
        self.is_listening = False
        self.toggle_listening_callback = toggle_listening_callback
        
        self.signals = Signals()
        self.signals.log_signal.connect(self._append_log)
        self.signals.status_signal.connect(self._update_status)
        
        self._setup_ui()
        
    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Header
        self.header = QLabel("Xyra AI")
        self.header.setFont(QFont("Helvetica", 24, QFont.Weight.Bold))
        self.header.setStyleSheet("color: #00e5ff;")
        self.header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.header)
        
        # Status
        self.status_label = QLabel("Status: Idle")
        self.status_label.setFont(QFont("Helvetica", 12))
        self.status_label.setStyleSheet("color: #ffffff;")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)
        
        # Log Area
        self.log_area = QTextEdit()
        self.log_area.setFont(QFont("Menlo", 10))
        self.log_area.setStyleSheet("background-color: #1e1e1e; color: #00ff00; border: none;")
        self.log_area.setReadOnly(True)
        layout.addWidget(self.log_area)
        
        # Button
        self.listen_btn = QPushButton("Start Listening")
        self.listen_btn.setFont(QFont("Helvetica", 12, QFont.Weight.Bold))
        self.listen_btn.setStyleSheet("""
            QPushButton {
                background-color: #00e5ff;
                color: #000000;
                border: none;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #00b3cc;
            }
        """)
        self.listen_btn.clicked.connect(self._on_button_click)
        layout.addWidget(self.listen_btn)
        
    def _on_button_click(self):
        self.is_listening = not self.is_listening
        if self.is_listening:
            self.listen_btn.setText("Stop Listening")
            self.set_status("Listening...")
        else:
            self.listen_btn.setText("Start Listening")
            self.set_status("Idle")
            
        threading.Thread(target=self.toggle_listening_callback, args=(self.is_listening,), daemon=True).start()
        
    def set_status(self, status):
        self.signals.status_signal.emit(f"Status: {status}")
        
    def _update_status(self, status_text):
        self.status_label.setText(status_text)
        
    def log_message(self, message):
        self.signals.log_signal.emit(message)
        
    def _append_log(self, message):
        self.log_area.append(message)


class AssistantUI:
    def __init__(self, toggle_listening_callback):
        self.app = QApplication.instance()
        if not self.app:
            self.app = QApplication(sys.argv)
        self.window = AssistantWindow(toggle_listening_callback)
        
    def set_status(self, status):
        self.window.set_status(status)
        
    def log_message(self, message):
        self.window.log_message(message)
        
    def run(self):
        self.window.show()
        sys.exit(self.app.exec())

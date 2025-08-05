import threading
import time
from stt import transcribe_audio
from websearch import search_google
from tts import speak
import tkinter as tk

class QuickyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quicky - AI Assistant")
        self.root.geometry("400x300")
        self.label = tk.Label(root, text="👂 Listening for wake word...", font=("Arial", 14))
        self.label.pack(pady=100)

        # Run wake word detection in the background
        threading.Thread(target=self.detect_wake_word, daemon=True).start()

    def detect_wake_word(self):
        while True:
            print("Listening for wake word...")
            time.sleep(2)  # Simulate waiting for wake word
            wake = True  # Simulate detected wake word
            if wake:
                self.label.config(text="🎤 Listening...")
                query = transcribe_audio()
                if query:
                    self.label.config(text=f"🧠 Searching for: {query}")
                    answer = search_google(query)
                    self.label.config(text="🔊 Speaking...")
                    speak(answer)
                else:
                    self.label.config(text="❌ Didn't catch that. Listening again.")
                time.sleep(3)
                self.label.config(text="👂 Listening for wake word...")

import tkinter as tk
from tkinter import scrolledtext
import threading
import speech_recognition as sr
from googlesearch import search
import requests
from bs4 import BeautifulSoup


class QuickyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quicky - AI Chat Assistant")
        self.root.geometry("600x500")

        # Chat display
        self.chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', font=('Arial', 12))
        self.chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Entry field
        self.entry = tk.Entry(root, font=('Arial', 12))
        self.entry.pack(padx=10, pady=(0, 10), fill=tk.X)
        self.entry.bind("<Return>", self.send_message)

        # Buttons
        send_button = tk.Button(root, text="Send", command=self.send_message)
        send_button.pack(side=tk.LEFT, padx=10, pady=(0, 10))

        mic_button = tk.Button(root, text="🎤", font=('Arial', 12), command=self.voice_command)
        mic_button.pack(side=tk.RIGHT, padx=10, pady=(0, 10))

        self.add_message("Quicky", "Hey! I'm Quicky. Ask me anything 👋")

    def add_message(self, sender, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, f"{sender}: {message}\n")
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')

    def send_message(self, event=None):
        user_input = self.entry.get().strip()
        if user_input:
            self.add_message("You", user_input)
            self.entry.delete(0, tk.END)
            threading.Thread(target=self.respond_to_message, args=(user_input,), daemon=True).start()

    def voice_command(self):
        self.add_message("System", "🎤 Listening...")
        threading.Thread(target=self.recognize_speech, daemon=True).start()

    def recognize_speech(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                audio = recognizer.listen(source, timeout=5)
                query = recognizer.recognize_google(audio)
                self.add_message("You (voice)", query)
                self.respond_to_message(query)
            except Exception as e:
                self.add_message("System", f"Voice error: {str(e)}")

    def respond_to_message(self, query):
        try:
            self.add_message("Quicky", "🔍 Searching Google...")
            for url in search(query, num_results=1):
                answer = self.scrape_google_result(url)
                self.add_message("Quicky", answer or "Couldn't find a clear answer.")
                break
        except Exception as e:
            self.add_message("Quicky", f"Error: {str(e)}")

    def scrape_google_result(self, url):
        try:
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')

            # Try to extract relevant paragraph
            paragraphs = soup.find_all('p')
            for p in paragraphs:
                text = p.get_text().strip()
                if 80 < len(text) < 500:
                    return text
            return "Found something, but couldn't extract details."
        except:
            return "Failed to fetch the page."

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = QuickyApp(root)
    root.mainloop()

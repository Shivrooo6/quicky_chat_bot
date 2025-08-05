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
        self.root.title("🤖 Quicky - AI Assistant")
        self.root.geometry("800x600")
        self.root.configure(bg="#121212")

        # Chat display
        self.chat_display = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, state='disabled', font=('Calibri', 14),
            bg="#1e1e1e", fg="#eeeeee", insertbackground="white", bd=0, relief=tk.FLAT
        )
        self.chat_display.pack(padx=20, pady=(20, 10), fill=tk.BOTH, expand=True, side=tk.TOP)


        # Entry field
        self.entry = tk.Entry(
            root, font=('Calibri', 13), bg="#2c2c2c", fg="#ffffff", insertbackground="white",
            relief=tk.FLAT, highlightthickness=1, highlightcolor="#007acc", highlightbackground="#007acc"
        )
        self.entry.pack(padx=20, pady=(0, 10), fill=tk.X, ipady=10)
        self.entry.bind("<Return>", self.send_message)

        # Button frame
        button_frame = tk.Frame(root, bg="#121212")
        button_frame.pack(side=tk.BOTTOM, pady=(0, 20), fill=tk.X, padx=20)
        

        # Send button
        send_button = tk.Button(
            button_frame, text="➤ Send", command=self.send_message,
            bg="#007acc", fg="white", font=('Calibri', 12, 'bold'), relief=tk.FLAT, padx=15, pady=8
        )
        send_button.pack(side=tk.LEFT)

        # Mic button
        mic_button = tk.Button(
            button_frame, text="🎙️ Speak", command=self.voice_command,
            bg="#292929", fg="white", font=('Calibri', 12), relief=tk.FLAT, padx=15, pady=8
        )
        mic_button.pack(side=tk.RIGHT)

        # Initial message
        self.add_message("Quicky", "👋 Hey! I'm Quicky, your Hinglish AI dost. Ask me kuch bhi!")

    def add_message(self, sender, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')

    def send_message(self, event=None):
        user_input = self.entry.get().strip()
        if user_input:
            self.add_message("You", user_input)
            self.entry.delete(0, tk.END)
            threading.Thread(target=self.respond_to_message, args=(user_input,), daemon=True).start()

    def respond_to_message(self, message):
        # Show analyzing message first
        self.add_message("Quicky", "🧠 Analyzing... Please wait...")

        emotional_response = self.get_emotional_response(message)
        google_response = self.search_google_answer(message)

        if emotional_response and google_response:
            final_response = f"{emotional_response}\n\n🔍 Here's what I found:\n{google_response}"
        elif google_response:
            final_response = google_response
        elif emotional_response:
            final_response = emotional_response
        else:
            final_response = "🤔 Sorry, I couldn't find anything useful. Try rephrasing?"

        # Remove analyzing message
        self.chat_display.config(state='normal')
        self.chat_display.delete("end-4l", "end-1l")
        self.chat_display.config(state='disabled')

        self.add_message("Quicky", final_response)

    def voice_command(self):
        self.add_message("System", "🎤 Listening...")
        threading.Thread(target=self.recognize_speech, daemon=True).start()

    def recognize_speech(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5)
                query = recognizer.recognize_google(audio)
                self.add_message("You (Voice)", query)
                self.respond_to_message(query)
            except sr.WaitTimeoutError:
                self.add_message("System", "⏱️ Timeout: No speech detected.")
            except sr.UnknownValueError:
                self.add_message("System", "❌ Sorry, I couldn't understand.")
            except sr.RequestError as e:
                self.add_message("System", f"🔌 Speech error: {e}")

    def get_emotional_response(self, msg):
        msg = msg.lower()

        sad_keywords = ["sad", "depressed", "alone", "anxious", "broken", "tired", "crying"]
        if any(word in msg for word in sad_keywords):
            return "🥺 Hey... I’m here for you. You're not alone. Want to talk about it?"

        if "health tip" in msg or "healthy" in msg:
            return "💡 Health Tip: Roz subah ek glass garam paani mein nimbu daalo – it helps detox and boosts metabolism! 🍋💧"

        if "motivate" in msg or "motivational" in msg or "motivation" in msg:
            return "🔥 You are stronger than you think. Har struggle tumhe ek level upar le jaata hai 💪 Keep going!"

        if "how are you" in msg:
            return "I'm always great when you're here 😄 Tum kaise ho?"

        if "love you" in msg:
            return "Awww 😍 I love you too yaar! You're amazing ❤️"

        hinglish_words = ["yaar", "kyu", "kya", "acha", "nahi", "haan", "chalega", "karna", "kaise"]
        if any(word in msg for word in hinglish_words):
            return "Bhai full desi vibes! Bindaas bol Hinglish mein 😎 — kya chahiye batao?"

        keyword_response = {
            "career": "Don't stress yaar. Apna time aayega 🔥 Just keep learning and trying.",
            "breakup": "Dil toota hai... par tu nahi! Rebuild yourself 💔❤️",
            "exam": "Tension mat le, tu syllabus se zyada smart hai 📚🔥",
            "crush": "Bas dekhte reh jaaoge ya baat bhi karoge? 😉",
            "coding": "Code likhna ek art hai bhai. You’re a digital Picasso! 👨‍💻🎨",
            "chai": "Ek garam chai aur dosti – life set ho jaati hai ☕💬",
            "coffee": "Coffee nahi... coder ka fuel hai yeh ☕👨‍💻",
            "travel": "Backpack ready karo! Safar mein hi toh zindagi hai ✈️🌍",
            "goal": "Ek ek step... consistency rakho. Result zarur milega 🔁",
            "python": "Ssssuper cool language hai 🐍 Kuch bhi bana sakte ho with Python!",
            "startup": "Startup = 100 ideas, 1 vision, aur unlimited chai ☕🚀",
            "job": "Job milegi yaar... skills bana, patience rakh, and apply karte ja 🚀",
            "life": "Life ek kadak chai jaisi honi chahiye – strong, warm, aur full of flavour ☕",
            "school": "Woh school ke din bhi kya din the 🏫 Kitne innocent the hum!",
            "family": "Family hi toh asli support system hoti hai ❤️",
            "music": "Music dil ka therapy hota hai 💓 Suno aur feel karo 🎧",
            "birthday": "Happy Birthdayyyy! 🥳 May your day be full of love & cake 🎂📶",
        }

        for keyword, reply in keyword_response.items():
            if keyword in msg:
                return reply

        return None

    def search_google_answer(self, query):
        try:
            for url in search(query, num_results=5):
                if "wikipedia" in url or "quora" in url or "how" in query.lower() or "what" in query.lower():
                    page = requests.get(url, timeout=5)
                    soup = BeautifulSoup(page.text, "html.parser")
                    paragraphs = soup.find_all("p")
                    for p in paragraphs:
                        text = p.get_text()
                        if len(text.strip()) > 100:
                            return text.strip()
            return "🤔 Couldn't find a good answer. Try rephrasing?"
        except Exception as e:
            return f"⚠️ Error searching Google: {e}"

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = QuickyApp(root)
    root.mainloop()

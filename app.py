import os
import tempfile
import tkinter as tk
from tkinter import ttk, messagebox
from dotenv import load_dotenv
from lara_sdk import Translator, Credentials
from gtts import gTTS
import pygame

# Load API credentials
load_dotenv()

ACCESS_KEY_ID = os.getenv("LARA_ACCESS_KEY_ID")
ACCESS_KEY_SECRET = os.getenv("LARA_ACCESS_KEY_SECRET")

# Initialize Lara
lara = None

if ACCESS_KEY_ID and ACCESS_KEY_SECRET:
    credentials = Credentials(
        access_key_id=ACCESS_KEY_ID,
        access_key_secret=ACCESS_KEY_SECRET
    )
    lara = Translator(credentials)

# Language options
languages = {
    "English": "en-US",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN",
    "Telugu": "te-IN",
    "Malayalam": "ml-IN",
    "Kannada": "kn-IN",
    "French": "fr-FR",
    "German": "de-DE",
    "Spanish": "es-ES",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA"
}

# Speech language codes
speech_languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

current_audio_path = None


# Translation function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    if not text:
        messagebox.showwarning("Warning", "Please enter text to translate.")
        return

    if not lara:
        messagebox.showerror(
            "Credentials Error",
            "Please check your Lara API credentials in the .env file."
        )
        return

    if source == target:
        messagebox.showwarning(
            "Warning",
            "Please select two different languages."
        )
        return

    try:
        result = lara.translate(
            text,
            source=source,
            target=target
        )

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result.translation)

    except Exception as error:
        messagebox.showerror("Translation Error", str(error))


# Clear function
def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)
    stop_audio()


# Copy function
def copy_text():
    translated = output_text.get("1.0", tk.END).strip()

    if translated:
        root.clipboard_clear()
        root.clipboard_append(translated)
        messagebox.showinfo("Copied", "Translation copied successfully!")
    else:
        messagebox.showwarning("Warning", "No translation to copy.")


# Listen to translation inside the application
def speak_translation():
    global current_audio_path

    translated = output_text.get("1.0", tk.END).strip()

    if not translated:
        messagebox.showwarning(
            "Warning",
            "Please translate some text first."
        )
        return

    selected_language = target_lang.get()
    speech_code = speech_languages[selected_language]

    try:
        stop_audio()

        speech = gTTS(text=translated, lang=speech_code)

        with tempfile.NamedTemporaryFile(
            delete=False, suffix=".mp3"
        ) as audio_file:
            current_audio_path = audio_file.name

        speech.save(current_audio_path)

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(current_audio_path)
        pygame.mixer.music.play()

        status_label.config(text="Playing translated audio...")

    except Exception as error:
        status_label.config(text="Audio playback failed.")
        messagebox.showerror(
            "Speech Error",
            "Unable to play audio. Check your internet connection.\n\n"
            + str(error)
        )


# Stop audio function
def stop_audio():
    global current_audio_path

    try:
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.music.unload()

        if current_audio_path and os.path.exists(current_audio_path):
            os.remove(current_audio_path)

        current_audio_path = None
        status_label.config(text="Audio stopped.")

    except Exception:
        status_label.config(text="Audio stopped.")


# Close application safely
def close_application():
    stop_audio()

    if pygame.mixer.get_init():
        pygame.mixer.quit()

    root.destroy()


# Main window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("800x700")
root.minsize(650, 600)
root.configure(bg="#F0F4F8")

# Heading
heading = tk.Label(
    root,
    text="LANGUAGE TRANSLATION TOOL",
    font=("Arial", 22, "bold"),
    bg="#F0F4F8",
    fg="#183B56"
)
heading.pack(pady=20)

# Language selection
language_frame = tk.Frame(root, bg="#F0F4F8")
language_frame.pack(pady=10)

tk.Label(
    language_frame,
    text="From:",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8"
).grid(row=0, column=0, padx=8)

source_lang = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=15
)
source_lang.set("English")
source_lang.grid(row=0, column=1, padx=8)

tk.Label(
    language_frame,
    text="To:",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8"
).grid(row=0, column=2, padx=8)

target_lang = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=15
)
target_lang.set("Tamil")
target_lang.grid(row=0, column=3, padx=8)

# Input section
tk.Label(
    root,
    text="Enter Text:",
    font=("Arial", 13, "bold"),
    bg="#F0F4F8"
).pack(anchor="w", padx=55, pady=(15, 5))

input_text = tk.Text(
    root,
    height=7,
    width=75,
    font=("Arial", 12),
    wrap="word"
)
input_text.pack(padx=45)

# Translate and Clear buttons
button_frame = tk.Frame(root, bg="#F0F4F8")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Translate",
    command=translate_text,
    bg="#1976D2",
    fg="white",
    font=("Arial", 12, "bold"),
    width=14
).grid(row=0, column=0, padx=8)

tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    font=("Arial", 12),
    width=12
).grid(row=0, column=1, padx=8)

# Output section
tk.Label(
    root,
    text="Translated Text:",
    font=("Arial", 13, "bold"),
    bg="#F0F4F8"
).pack(anchor="w", padx=55, pady=(5, 5))

output_text = tk.Text(
    root,
    height=7,
    width=75,
    font=("Arial", 12),
    wrap="word",
    bg="#FFFFFF"
)
output_text.pack(padx=45)

# Copy, Listen and Stop buttons
output_button_frame = tk.Frame(root, bg="#F0F4F8")
output_button_frame.pack(pady=15)

tk.Button(
    output_button_frame,
    text="Copy Translation",
    command=copy_text,
    bg="#388E3C",
    fg="white",
    font=("Arial", 12, "bold"),
    width=18
).grid(row=0, column=0, padx=5)

tk.Button(
    output_button_frame,
    text="Listen to Translation",
    command=speak_translation,
    bg="#7B1FA2",
    fg="white",
    font=("Arial", 12, "bold"),
    width=22
).grid(row=0, column=1, padx=5)

tk.Button(
    output_button_frame,
    text="Stop Audio",
    command=stop_audio,
    bg="#D32F2F",
    fg="white",
    font=("Arial", 12, "bold"),
    width=14
).grid(row=0, column=2, padx=5)

# Audio status
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 11),
    bg="#F0F4F8",
    fg="#183B56"
)
status_label.pack(pady=5)

# Start application
root.protocol("WM_DELETE_WINDOW", close_application)
root.mainloop()
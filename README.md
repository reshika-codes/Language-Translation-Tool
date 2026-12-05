Language Translation Tool

Project Overview

The Language Translation Tool is a Python desktop application developed using Tkinter. It allows users to translate text between multiple languages and listen to the translated text through audio playback.

Features

- Text translation using Lara Translate API
- Multiple language options
- Simple and user-friendly interface
- Copy translated text
- Text-to-speech functionality
- Audio playback within the application
- Stop audio option

Technologies Used

- Python
- Tkinter
- Lara Translate API
- gTTS
- Pygame CE

Installation

1. Install Python.

2. Download or clone this repository.

3. Install the required packages:
   
   "pip install -r requirements.txt"

4. Create a ".env" file in the project folder.

5. Add your own Lara API credentials:
   
   "LARA_ACCESS_KEY_ID=your_access_key"
   
   "LARA_ACCESS_KEY_SECRET=your_secret_key"

6. Run the application:
   
   "python app.py"

Project Structure

- "app.py" – Main application
- "requirements.txt" – Required Python packages
- ".gitignore" – Files excluded from GitHub
- ".env" – Private API credentials (not uploaded)

Conclusion

This project provides a simple way to translate text and listen to translations using a Python-based desktop application.
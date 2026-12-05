  Language Translation Tool

1. Project Overview

The Language Translation Tool is a web-based application developed using Python and Streamlit. It allows users to translate text between multiple languages and listen to the translated text through audio playback.

2. Features

- Supports 12 different languages.
- Translates text from one language to another.
- Provides audio playback for translated text.
- Simple and user-friendly interface.
- Displays translation results instantly.

3. Technologies Used

- Python
- Streamlit
- Lara Translate SDK
- Google Text-to-Speech (gTTS)
- python-dotenv
- GitHub

4. Installation

- Install Python on your system.
- Clone or download the GitHub repository.
- Install the required libraries using:

pip install -r requirements.txt

- Create a ".env" file and configure your Lara API credentials.
- Run the application using:

streamlit run app.py

5. Project Structure

Language-Translation-Tool/
-  app.py
-  requirements.txt
-  README.md
- .gitignore

- "app.py" – Main application code.
- "requirements.txt" – Required libraries.
- "README.md" – Project documentation.
- ".gitignore" – Excludes private files.

6. Application Workflow

- Select the source and target languages.
- Enter the text.
- Click Translate.
- View the translated result.
- Click Listen to Translation to play the audio.

7. Future Enhancements

- Add more languages.
- Introduce voice input.
- Maintain translation history.
- Support audio downloads.

8. Conclusion

The Language Translation Tool makes communication easier by providing text translation and audio playback in a single web application. This project demonstrates the practical use of Python, API integration, and web development.

9. Project Information

- Project: Language Translation Tool
- Category: Internship Project
- Platform: Python and Streamlit

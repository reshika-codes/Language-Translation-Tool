import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from lara_sdk import Translator, Credentials
from gtts import gTTS

# Load API credentials
load_dotenv()

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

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
speech_codes = {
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

# Application heading
st.title("🌍 Language Translation Tool")
st.write("Translate text between multiple languages and listen to the translation!")

st.divider()

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from",
        list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Translate to",
        list(languages.keys()),
        index=1
    )

# Input text
input_text = st.text_area(
    "Enter your text",
    height=150,
    placeholder="Type your text here..."
)

# Translation
if st.button("🌐 Translate", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            access_key_id = st.secrets["LARA_ACCESS_KEY_ID"]
            access_key_secret = st.secrets["LARA_ACCESS_KEY_SECRET"]

            if not access_key_id or not access_key_secret:
                st.error("API credentials are missing. Please configure them.")
            else:
                credentials = Credentials(
                    access_key_id=access_key_id,
                    access_key_secret=access_key_secret
                )

                translator = Translator(credentials)

                with st.spinner("Translating..."):
                    result = translator.translate(
                        input_text,
                        source=languages[source_language],
                        target=languages[target_language]
                    )

                st.session_state["translation"] = result.translation
                st.session_state["target_language"] = target_language

                st.success("Translation completed!")

        except Exception as error:
            st.error(f"Translation failed: {error}")

# Display translation
if "translation" in st.session_state:

    st.subheader("Translated Text")

    translated_text = st.session_state["translation"]

    st.text_area(
        "Translation",
        value=translated_text,
        height=150
    )

    # Copy translation
    st.code(translated_text)

    # Text-to-speech
    if st.button("🔊 Listen to Translation", use_container_width=True):

        try:
            import io

            target = st.session_state["target_language"]
            speech_language = speech_codes[target]

            with st.spinner("Preparing audio..."):
                speech = gTTS(
                    text=translated_text,
                    lang=speech_language
                )

                audio_buffer = io.BytesIO()
                speech.write_to_fp(audio_buffer)
                audio_buffer.seek(0)

            st.audio(audio_buffer.getvalue(), format="audio/mp3")

        except Exception as error:
            st.error(f"Audio generation failed: {error}")

st.divider()

st.caption("Language Translation Tool | Built with Python and Streamlit")

# CodeAlpha Language Translation Tool

Built a Language Translation Tool web application using Python and Streamlit for CodeAlpha AI Internship Task 1. It supports multi-language text translation powered by GoogleTranslator with an automatic MyMemoryTranslator fallback for reliability, along with gTTS text-to-speech audio output.

## Features
- Multi-language translation with Auto Detect support
- Automatic fallback to MyMemoryTranslator when rate limits occur
- Text-to-speech audio playback using gTTS

## How to Run Locally
pip install -r requirements.txt
streamlit run app.py
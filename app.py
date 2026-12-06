import io
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator
from gtts import gTTS

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.caption("CodeAlpha AI Internship - Task 1")

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
}

TARGET_LANGUAGES = {k: v for k, v in LANGUAGES.items() if v != "auto"}

MYMEMORY_CODES = {
    "en": "en-GB",
    "ta": "ta-IN",
    "hi": "hi-IN",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ja": "ja-JP",
}


def translate_with_fallback(text: str, src_code: str, tgt_code: str) -> tuple[str, str]:
    try:
        result = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
        if result:
            return result, "GoogleTranslator"
    except Exception:
        pass

    mm_source = "autodetect" if src_code == "auto" else MYMEMORY_CODES.get(src_code, src_code)
    mm_target = MYMEMORY_CODES.get(tgt_code, tgt_code)
    result = MyMemoryTranslator(source=mm_source, target=mm_target).translate(text)
    return result, "MyMemoryTranslator (Fallback)"


col1, col2 = st.columns(2)
with col1:
    source_name = st.selectbox("Source Language", list(LANGUAGES.keys()), index=0)
with col2:
    target_name = st.selectbox("Target Language", list(TARGET_LANGUAGES.keys()), index=1)

source_text = st.text_area("Enter text to translate", height=140, placeholder="Type here...")

if st.button("Translate"):
    cleaned = source_text.strip()
    if not cleaned:
        st.warning("Please enter some text first.")
    elif LANGUAGES[source_name] == TARGET_LANGUAGES[target_name]:
        st.info("Source and target languages are the same.")
    else:
        try:
            translated, engine_used = translate_with_fallback(
                cleaned,
                LANGUAGES[source_name],
                TARGET_LANGUAGES[target_name],
            )

            st.subheader("Translated Text")
            st.success(translated)
            st.code(translated, language=None)
            st.caption(f"Translated using: {engine_used}")

            tts = gTTS(text=translated, lang=TARGET_LANGUAGES[target_name])
            audio_buf = io.BytesIO()
            tts.write_to_fp(audio_buf)
            audio_buf.seek(0)
            st.audio(audio_buf, format="audio/mp3")
        except Exception as exc:
            st.error(f"Translation failed: {exc}")

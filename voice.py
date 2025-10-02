import streamlit as st
from openai import OpenAI
import io

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("TTS Test")

if st.button("Test Audio"):
    audio_resp = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="fable",
        input="This is a simple TTS test."
    )
    audio_bytes = io.BytesIO(audio_resp.read())
    st.write(f"Audio length: {len(audio_bytes.getbuffer())} bytes")
    audio_bytes.seek(0)
    st.audio(audio_bytes, format="audio/mp3")

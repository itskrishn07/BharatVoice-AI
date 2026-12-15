import streamlit as st

audio = st.audio_input("Record your audio")

if audio:
    with open("recorded_audio.wav", "wb") as f:
        f.write(audio.getbuffer())
    st.success("Saved to recorded_audio.wav")

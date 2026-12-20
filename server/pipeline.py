import os
import numpy as np
import sounddevice as sd
import soundfile as sf
from scipy.io.wavfile import write
from sarvamai import SarvamAI
from sarvamai.play import save
from dotenv import load_dotenv


def audio_callback(indata, frames, time, status):
    """Called automatically by sounddevice for each incoming audio block."""
    if status:
        print(f"Audio status warning: {status}")
    audio_chunks.append(indata.copy())


def record_until_enter(output_filename="input.wav"):
    audio_chunks.clear()
    input("Press Enter to start recording...")

    with sd.InputStream(
        samplerate=fs, channels=1, dtype="int16", callback=audio_callback
    ):
        input("Recording... Press Enter to stop.\n")

    print("Recording stopped. Processing...")

    if audio_chunks:
        full_audio = np.concatenate(audio_chunks, axis=0)
        write(output_filename, fs, full_audio)
        print(f"Saved recording to {output_filename}")
        return True
    else:
        print("No audio captured.")
        return False


def speech_to_text(history):
    try:
        with open("input.wav", "rb") as audio_file:
            response = client.speech_to_text.transcribe(
                file=audio_file,
                model="saaras:v4",
                mode="transcribe",
                keyterms=["Sarvam", "New Delhi", "Vistaar"],
            )

        transcript = (response.transcript or "").strip()
        if not transcript:
            print("No speech detected in audio.")
            return False

        print(f"You: {transcript}")
        history.append({"role": "user", "content": transcript})
        return True

    except Exception as e:
        print(f"Speech-to-text error: {e}")
        return False


def chat_model(history):
    try:
        response = client.chat.completions(
            messages=history,
            model="sarvam-105b",
            max_tokens=1024,  # Gives the reasoning model enough room to output final content
            stream=False,
        )

        reply = (response.choices[0].message.content or "").strip()
        if not reply:
            print("Model returned an empty reply.")
            history.pop()
            return False

        print(f"Sarvam AI: {reply}\n")
        history.append({"role": "assistant", "content": reply})
        return True

    except Exception as e:
        print(f"Error occurred while communicating with Sarvam AI: {e}\n")
        if history and history[-1]["role"] == "user":
            history.pop()
        return False


def text_to_speech(history):
    if not history or history[-1]["role"] != "assistant":
        return False

    reply_text = (history[-1].get("content") or "").strip()
    if not reply_text:
        print("Empty text; skipping TTS.")
        return False

    try:
        response = client.text_to_speech.convert(
            text=reply_text,
            language_code='en-IN',
            model="bulbul:v4-flash",
            speaker="shubh_enhi_companion",
        )
        save(response, "output.wav")
        return True
    except Exception as e:
        print(f"Text-to-speech error: {e}")
        return False


def voice_output():
    data, sample_rate = sf.read("output.wav")
    sd.play(data, sample_rate)
    sd.wait()


if __name__ == "__main__":
    fs = 16000
    audio_chunks = []

    load_dotenv()
    sarvam_api_key = os.getenv("SARVAM_API_KEY")

    client = SarvamAI(api_subscription_key=sarvam_api_key)
    history = []

    print("-------------------- Welcome to the AI Voice Chatbot ------------------")

    while True:
        user = input(
            "\nEnter 'stop' or 'exit' to terminate chatbot, or press Enter to continue: "
        ).strip().lower()
        if user in ["stop", "exit"]:
            print("Thanks for interacting with us!")
            break

        if not record_until_enter():
            continue
        if not speech_to_text(history):
            continue
        if not chat_model(history):
            continue
        if text_to_speech(history):
            voice_output()

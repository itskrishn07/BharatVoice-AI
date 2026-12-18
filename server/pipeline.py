# All imports 
import os
import numpy as np
import sounddevice as sd
import sounddevice as sd
import soundfile as sf
from scipy.io.wavfile import write
from sarvamai import SarvamAI
from sarvamai.play import save
from dotenv import load_dotenv

# First take voice input from the python terminal 

fs = 16000  # 16 kHz sample rate (ideal for speech/voice AI)
audio_chunks = []

def audio_callback(indata, frames, time, status):
    """Called automatically by sounddevice for each incoming audio block."""
    if status:
        print(f"Audio status warning: {status}")
    audio_chunks.append(indata.copy())  # Copy buffer so it isn't overwritten

def record_until_enter(output_filename="input.wav"):
    audio_chunks.clear()
    input("Press Enter to start recording...")

    # Open the microphone stream in the background
    with sd.InputStream(
        samplerate=fs, channels=1, dtype="int16", callback=audio_callback
    ):
        input("Recording... Press Enter to stop.\n")

    print("Recording stopped. Processing...")

    # Combine all recorded chunks into one continuous NumPy array
    if audio_chunks:
        full_audio = np.concatenate(audio_chunks, axis=0)
        write(output_filename, fs, full_audio)
        print(f"Saved recording to {output_filename}")
    else:
        print("No audio captured.")
record_until_enter()

# Second, convert voice into text using Saaras v4 model

load_dotenv()
sarvam_api_key = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=sarvam_api_key,
)

history = []

# Transcribe mode (default)
try:
    response = client.speech_to_text.transcribe(
        file=open("input.wav", "rb"),
        model="saaras:v4",
        mode="transcribe",  # or "translate", "verbatim", "translit", "codemix"
        keyterms=["Sarvam", "New Delhi", "Vistaar"]  # optional, up to 50 terms
    )

    history.append({"role": "user", "content": response.transcript})

except Exception as e:
    print(f"Something went wrong: {e}")

# Hit to conversation model and get the response

try:
    response = client.chat.completions(
        messages=history,
        model="sarvam-105b",
        stream=False,
    )

    # print(f"Sarvam AI: {reply}\n")
    # print("Sarvam AI: ", end="", flush=True)
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})

except Exception as e:
    print(f"Error occured while communicating with Sarvam AI: {e}\n")
    # Remove the failed user message so history stays alternating
    history.pop()

# print(history[-1]["content"])

# Convert response into ai voice and put as output to the user

response = client.text_to_speech.convert(
    text=history[-1]["content"],
    language_code="en-IN",
    model="bulbul:v4-flash",
    speaker="shubh_enhi_companion",
)

save(response, "output.wav")

import sounddevice as sd
import soundfile as sf

# Read the audio samples and sample rate
data, sample_rate = sf.read("output.wav")

# Play the audio and block until it finishes
sd.play(data, sample_rate)
sd.wait()

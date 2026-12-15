import os
from sarvamai import SarvamAI
from dotenv import load_dotenv

load_dotenv()
sarvam_api_key = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=sarvam_api_key,
)

# Transcribe mode (default)
try:
    response = client.speech_to_text.transcribe(
        file=open("recorded_audio.wav", "rb"),
        model="saaras:v4",
        mode="transcribe",  # or "translate", "verbatim", "translit", "codemix"
        keyterms=["Sarvam", "New Delhi", "Vistaar"]  # optional, up to 50 terms
    )

    print(response.transcript)
except Exception as e:
    print(f"Something went wrong: {e}")

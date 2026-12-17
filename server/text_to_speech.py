import os
from sarvamai import SarvamAI
from dotenv import load_dotenv
from sarvamai.play import save

load_dotenv()
sarvam_api_key = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=sarvam_api_key,
)

response = client.text_to_speech.convert(
    text="Hello, my name is krishna gupta, i am a final year btech computer science engineering student at TMU!",
    language_code="en-IN",
    model="bulbul:v4-flash",
    speaker="shubh_enhi_companion",
)

save(response, "output.wav")

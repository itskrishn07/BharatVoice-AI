import os
from sarvamai import SarvamAI
from dotenv import load_dotenv

load_dotenv()
sarvam_api_key = os.getenv("SARVAM_API_KEY")

client = SarvamAI(api_subscription_key=sarvam_api_key)

response = client.chat.completions(
    messages=[
        {
            "content": "Mujhe ye batao ki mai ai engineer kaise ban sakta hu?",
            "role": "user"
        }
    ],
    model="sarvam-105b",
)

print(response.choices[0].message.content)
import os
from sarvamai import SarvamAI
from dotenv import load_dotenv

load_dotenv()
sarvam_api_key = os.getenv("SARVAM_API_KEY")

if not sarvam_api_key:
    raise ValueError("SARVAM_API_KEY not found. Check your .env file.")

client = SarvamAI(api_subscription_key=sarvam_api_key)

print("------------------ Welcome to AI Chatbot -------------------")
print("Type 'exit' or 'quit' to stop.\n")

history = []

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ['exit', 'quit']:
        print("Goodbye!")
        break
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions(
            messages=history,
            model="sarvam-105b",
            stream=True,
        )

        # print(f"Sarvam AI: {reply}\n")
        print("Sarvam AI: ", end="", flush=True)
        reply = ''
        for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content:
                text_piece = chunk.choices[0].delta.content
                print(text_piece, end="", flush=True)
                reply += text_piece
        
        print('\n')
        history.append({"role": "assistant", "content": reply})

    except Exception as e:
        print(f"Error occured while communicating with Sarvam AI: {e}\n")
        # Remove the failed user message so history stays alternating
        history.pop()



    
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key= os.getenv("GOOGLE_API_KEY")
)

user_input = input("You: ")

conversation_history = [
    {"role": "system", "content": user_input}
]

while True:
    user_input = user_input

    if user_input.lower() == "quit":
        break

    completion = client.chat.completions.create(
    model = "google/gemma-3n-e4b-it:free",
    messages = conversation_history
    )

    response = f"bot: {completion.choices[0].message.content}"
    print(response)
    conversation_history.append({"role": "You are a hopful assistant that provides clear and objetive responses!", "content": response})


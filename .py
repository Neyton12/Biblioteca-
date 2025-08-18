from openai import OpenAI


while True:
    user_input = input("> ")

    if user_input.lower() == "quit":
        break

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key= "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",
        )

    completion = client.chat.completions.create(
    model="google/gemma-3n-e2b-it:free",
    messages=[
        {
            "role": "user",
            "content": user_input, user_input : "You are a useful assistant that gives clear and    objective responses"
        }
    ]
    )

    print(f"bot: {completion.choices[0].message.content}")

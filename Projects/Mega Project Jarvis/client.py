# pip install openai
from openai import OpenAI

client = OpenAI(
    api_key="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",
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual named Jarvis assistant skilled in explaining tasks like Alexa."},
        {
            "role": "user",
            "content": "What is coding?"
        }
    ]
   
)

print(completion.choices[0].message.content)  # Ensure you access the content correctly

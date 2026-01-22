from dotenv import load_dotenv
import os
from openai import OpenAI


# Create client (API key is read from environment variable)
client = OpenAI(api_key="")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Explain REST APIs in simple terms"}
    ]
)

print(response.choices[0].message.content)

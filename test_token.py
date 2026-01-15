import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

hf_token = os.getenv("API_TOKEN")

client = InferenceClient(token=hf_token)

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "How many Gpu are there in the world?"
        }
    ],
)

print(completion.choices[0].message.content)

print("hey")
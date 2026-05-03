import os
import json
from huggingface_hub import InferenceClient
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv())  # Load environment variables from .env file

client = InferenceClient(
    api_key=os.getenv("HF_READ_ONLY_API_KEY")
)

def get_completion(prompt, model="meta-llama/Meta-Llama-3-8B-Instruct"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a very experienced top class standup comedian. Make it short, only 2 lines"},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

prompt = 'Tell me a joke about donald trump'
print(get_completion(prompt))
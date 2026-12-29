import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("Groq_Api_key")

if not my_api_key:
    raise ValueError("Api key is not valid")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt1 = "Hi"
prompt2 = "Explain time travel in details"
prompt3 = "Write a essay of 1000 words on gen ai"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message={
        "role": role,
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages,temperature=1, max_tokens=50 )
    usage = response.usage
    print(f"Prompt: {prompt} --> Your tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} Finish Reason: {response.choices[0].finish_reason}")


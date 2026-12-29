import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api = os.getenv("Groq_Api_key")
if not my_api:
    raise ValueError("Api key is not valid")

client = Groq(api_key = my_api)
model = "openai/gpt-oss-120b"
role = "user"
content = "Do you know Padho with Pratyush"
message = {
    "role" : role,
    "content" : content
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
print(response)
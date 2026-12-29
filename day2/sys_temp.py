import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("Groq_Api_key")

if not my_api_key:
    raise ValueError("Api key is invalid")
client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
content = "I love you more"

message_system = {
    "role" : "system",
    "content": "You are my loving girlfriend"
}
message = {
    "role" : role,
    "content" : content
}

messages = [message_system, message]

response = client.chat.completions.create(model = model, messages = messages, temperature = 2)

answer = response.choices[0].message.content
print(answer)
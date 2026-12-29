import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("Groq_APi_key")

if not my_api_key:
    raise ValueError("Api key is invalid")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

# structure it
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema = Ticket.model_json_schema()
response_format = {
    "type":"json_object"
}

system_prompt = f"""
Extract the personal information from the ticket sctrictly based on this schema
{schema}
"""
message_system = {
    "role":"system",
    "content":system_prompt
}

text = "My name is Sourodip. I have an iphone which is not working at all. My address is Phagwara,Punjab. My email address is abc123@gmail.com. My contact number is  +91 1234567890."
prompt = f"""
This is customer ticket. Please extracct the personal information from this.
{text}
"""

message = {
    "role": "user",
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model,messages=messages,temperature=1)
answer = response.choices[0].message.content
print(answer)

#how to read the data
import json
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)
import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("Groq_Api_key")
if not my_api_key:
    raise ValueError("Invalid Api key")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
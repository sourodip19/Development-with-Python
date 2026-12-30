import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("Groq_APi_key")
if not my_api_key:
    raise ValueError("Invalid Api Key")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    return answer

bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK:
You have to classify the issue in a category
#CONSTRAINT
You have to classify the issue in one of three categories namely billling, technical, return
#OUTPUT FORMAT
Your answer should be in a one word only. The one word should be one of the categories given in the constraints
#EXAMPLE
For instance if a user complain says he wants a refund then the category is return
#FALLBACK
if the issue is unrelated to any of the categories mentioned in constraints, then the answer should be other

This is a user complaint:
My girlfriend left me
Classify this
"""

print(llm_ans(bad_prompt))
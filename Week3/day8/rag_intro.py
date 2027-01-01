import os
from groq import Groq
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
my_api_key = os.getenv("Groq_Api_key")
if not my_api_key:
    raise ValueError("Api key is not valid")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


#step1 - create a knowledge base
knowledge_base = {
    "age":"Pratyush Narin's age is 25",
    "networth":"Pratyush Narin's net worth is 2000 dollar"
}
#step2 - create a retrival software
def retrieve(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "networth" in question:
        return knowledge_base["networth"]
    else :
        return None

def ask_llm(question):
    context = retrieve(question)
    sys_prompt = f"""Answer in one line. Follow the context . Dont hallucinate information. context = {context}"""
    sys_message = {
        "role":"system",
        "content":sys_prompt
    }
    user_message = {
        "role":"user",
        "content":question
    }
    messages = [sys_message, user_message]
    response_stream = client.chat.completions.create(model=model, messages=messages, stream=True)
    for chunk in response_stream:
        answer = chunk.choices[0].delta.content
        if answer:
            print(answer,end="",flush=True)

question = "Do you know how old Padhowithpatyush is ?"
ask_llm(question)

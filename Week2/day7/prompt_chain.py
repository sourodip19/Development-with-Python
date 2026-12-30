import os
from groq import Groq
from dotenv import load_dotenv
from time import sleep
load_dotenv()

my_api_key = os.getenv("Groq_Api_key")
if not my_api_key:
    raise ValueError("Invalid API key")

model = "openai/gpt-oss-120b"
client = Groq(api_key=my_api_key)

job_description = """
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""
RESUME = """
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker
"""

def ask_llm(system_prompt, user_prompt):
    system_message = {
        "role":"system",
        "content":system_prompt
    }
    user_message = {
        "role":"user",
        "content":user_prompt
    }
    messages = [system_message, user_message]
    response = client.chat.completions.create(model=model, messages=messages, stream=True)
    for chunk in response:
        answer = chunk.choices[0].delta.content
        if answer:
            print(answer,end="",flush=True)
    

def step1_resume_extract():
    #extract skills from resume
    system_prompt="""
   You are a professional HR assistant. Extract the skills from the candidates resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information 
"""
    user_prompt=f"""
    Extract the skills from this resume
    {RESUME}
"""
    return ask_llm(system_prompt,user_prompt)

def step2_jd_extract():
    #extract skills from resume
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the candidates resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information 
    """
    user_prompt=f"""
    Extract the skills from this jd
    {job_description}
    """
    return ask_llm(system_prompt,user_prompt)

def step3_match(candidate,jd):
    system_prompt="""
        You are a professional HR assistant. compare the skills of candidate and the skills required in the JD and produce a final score between
    1 and 100. also produce a short verdict whther the candidate is a good fit for the r
    """
    user_prompt=f"""
        Compare and match the skills
        JD:
        {jd}
        Candidate:
        {candidate}
        """
    return ask_llm(system_prompt, user_prompt)

candidate = step1_resume_extract()
sleep(2)
jd = step2_jd_extract()
sleep(2)
score = step3_match(candidate, jd)
print(score)
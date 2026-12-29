from document_reader import extract_text
import os
from dotenv import load_dotenv
from groq import Groq
from jobDescSchema import JobD
from resumeSchemas import Resume
from pydantic import BaseModel
from pathlib import Path
import time
from MatchResultSchema import MatchResult
load_dotenv()
my_api_key = os.getenv("Groq_Api_key")
if not my_api_key:
    raise ValueError("Invalid Api key")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

job_description = """
About the Role
We’re looking for a Software Developer to design, build, test, and maintain reliable applications across the full software development lifecycle. You’ll work alongside product managers, designers, and engineers to turn specs into clean, maintainable code and ship features that hold up in production.
Key Responsibilities
• Feature Development: Build and maintain backend services, APIs, and web components using modern frameworks (e.g., Python with FastAPI/Django, Node.js, or similar).
• Data & Storage: Design schemas, write efficient queries, and manage migrations across relational and document databases (e.g., PostgreSQL/MySQL, MongoDB).
• Integrations & AI Workflows: Integrate third-party services, webhooks, and LLM/AI endpoints with proper error handling, rate limits, and observability.
• Testing & Quality: Write unit and integration tests, participate in code reviews, and debug production issues without masking root causes.
• Deployment & Ops: Use Git workflows and CI/CD pipelines to deploy to cloud environments (AWS, Azure, or GCP) and monitor latency, logs, and uptime.
• Documentation: Keep API specs, setup steps, and architecture notes accurate so teammates aren’t guessing.
Required Qualifications
• Experience: 0–2+ years of hands-on coding experience (internships, shipped projects, or prior roles count for junior/entry tracks).
• Core Fundamentals: Solid grasp of data structures, algorithms, OOP, HTTP, and debugging.
• Stack: Practical proficiency in at least one backend language (Python, Java, JS/TS, C#) and SQL.
• Tooling: Comfort with Git, Linux/CLI basics, and Agile sprint workflows.
Nice to Have
• Experience with Docker, Redis, message queues, or basic cloud infrastructure.
• Exposure to evaluation, prompt versioning, or RAG pipelines for AI-backed features.
• Familiarity with automated testing tools and performance profiling.
"""

jobd_schema = JobD.model_json_schema()

system_prompt = f"""
You are an expert HR assistant.
Your job is to analyze job description and extract structred information from them.str
Return only valid JSON matching this schema:
{jobd_schema}
IMPORTANT:
DO not return the schema itself
Do not return fields like properties, titles and type
Fill the schema with actual information extracted from the job description

If minimum exprience is not mentioned return null
If information for a list is missing return an empty list
Do not invent information
"""

user_prompt = f"""
Analyze the following job description: 
{job_description}
"""

system_message = {
    "role": "system",
    "content": system_prompt
}

user_message = {
    "role":"user",
    "content": user_prompt
}

response_format={
    "type":"json_object"
}

messages=[system_message, user_message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer = response.choices[0].message.content

raw_json = answer

import json
job_data = json.loads(raw_json)

job = JobD(**job_data)

print(job)

resume_schema = Resume.model_json_schema()



def final_score(job, resume):
    match_schema = MatchResult.model_json_schema()
    prompt = f"""
    You are an HR recruiter.

    Compare the candidate's resume with the job description.

    JOB DESCRIPTION:
    {job.model_dump_json(indent=2)}

    CANDIDATE RESUME:
    {resume.model_dump_json(indent=2)}
    Return JSON matching this schema:

    {match_schema}

    Give me:

    1. Candidate name
    2. Matching skills
    3. Missing important skills
    4. Whether experience requirement is met
    5. Overall match percentage from 0 to 100
    6. A short final verdict

    Keep the response concise and easy to read.
    """
    message={
        "role": "user",
        "content" : prompt
    }
    messages=[message]
    response_format={
        "type": "json_object"
    }
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    data = json.loads(response.choices[0].message.content)
    return MatchResult(**data)


def parse_resume(resume_text):
    system_prompt = f"""
    You are an expert resume parser.

    Extract information from the resume based on its meaning,
    not only based on exact section headings.

    Different resumes may use different headings.

    For example:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internships

    These may all contain relevant experience.

    Skills may also appear in the skills section, work experience,
    internships or projects.

    Return ONLY valid JSON matching this schema:

    {resume_schema}

    Important rules:

    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume.
    """
    user_prompt = f"""
    Parse the following resume:
 {resume_text}
    """
    message_system={
        "role" : "system",
        "content" : system_prompt
    }
    message_user={
        "role" : "user",
        "content" : user_prompt
    }
    messages=[message_system, message_user]
    response_format={
        "type": "json_object"
    }
    response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    raw_output = response.choices[0].message.content
    data = json.loads(raw_output)
    resume = Resume(**data)
    return resume

resume_folder = Path("resumes")
all_results = []

for file_path in resume_folder.iterdir():
    if not file_path.is_file():
        continue

    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue


    resume_text = extract_text(file_path)
    parsed_resume = parse_resume(resume_text)
    time.sleep(5)
    result = final_score(job, parsed_resume)
    time.sleep(5)
    print("Score:", result.score)
    all_results.append({
    "name": result.candidate_name,
    "score": result.score,
    "matching_skills": result.matching_skills,
    "missing_skills": result.missing_skills,
    "experience_requirement_met": result.experience_requirement_met,
    "verdict": result.verdict
})

print("Total resumes processed:", len(all_results))
print("\n========== ALL CANDIDATE RESULTS ==========")

for candidate in all_results:
    print("\nName:", candidate["name"])
    print("Score:", candidate["score"], "%")
    print("Matching Skills:", candidate["matching_skills"])
    print("Missing Skills:", candidate["missing_skills"])
    print("Experience Requirement Met:", candidate["experience_requirement_met"])
    print("Verdict:", candidate["verdict"])
    print("-" * 50)
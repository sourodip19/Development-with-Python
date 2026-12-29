from Week1.AiResumeAnalyzer.resumeSchemas import (
    Resume,
    PersonalDetails,
    Skills,
    Projects,
    Project,
    Education
)

resume = Resume(
    personal_details=PersonalDetails(
        name="Sourodip Dey",
        email="sourodip@example.com"
    ),
    skills=Skills(
        programming_languages=["Python", "Java"],
        backend_technologies=["Django", "FastAPI"]
    ),
    projects=Projects(
        projects=[
            Project(
                name="AI Resume Analyzer",
                description="An AI-powered resume analysis system",
                technologies=["Python", "Groq", "Pydantic"]
            )
        ]
    ),
    education=Education(
        institution="Lovely Professional University",
        degree="B.Tech",
        field_of_study="Computer Science",
        grade="7.43 CGPA"
    )
)

print(resume.model_dump_json(indent=2))

print(Resume.model_json_schema())
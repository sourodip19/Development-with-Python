from pydantic import BaseModel
class JobD(BaseModel):
    role:str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_exprience: float | None
    education_requirements: list[str]
    responsibilites: list[str]


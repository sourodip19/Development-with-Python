from pydantic import BaseModel, Field

class Skills(BaseModel):
    programming_languages : list[str] = Field(default_factory=list)
    backend_technologies : list[str] = Field(default_factory=list)
    frontend_technologies : list[str] = Field(default_factory=list)
    database : list[str] = Field(default_factory=list)
    soft_skills : list[str] = Field(default_factory=list)
    devops_cloud : list[str] = Field(default_factory=list)

class Project(BaseModel):
    name: str
    description: str
    technologies: list[str] = Field(default_factory=list)

class Projects(BaseModel):
    projects : list[Project] = Field(default_factory=list)

class Education(BaseModel):
    institution: str | None = None
    degree: str | None = None
    field_of_study: str | None = None
    duration: str | None = None
    grade: str | None = None

class PersonalDetails(BaseModel):
    name:str|None = None
    email:str|None = None
    mobile_number:str|None = None

class Exprience(BaseModel):
    company_name:str|None = None
    duration: str|None = None
    skills_used: list[str] = Field(default_factory=list)
    role: str|None = None

class Expriences(BaseModel):
    expriences: list[Exprience] = Field(default_factory=list)

class Resume(BaseModel):
    personal_details: PersonalDetails = Field(default_factory=PersonalDetails)
    skills: Skills = Field(default_factory=Skills)
    projects: Projects = Field(default_factory=Projects)
    education: Education = Field(default_factory=Education)
    exprience: Expriences = Field(default_factory=Expriences)

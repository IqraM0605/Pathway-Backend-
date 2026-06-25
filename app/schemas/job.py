from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class JobCreate(BaseModel):
    title: str
    company: Optional[str] = None
    team: Optional[str] = None
    location: Optional[str] = None
    type: Optional[str] = "Full-time"
    level: Optional[str] = None
    salary_range: Optional[str] = None
    description: str
    responsibilities: Optional[List[str]] = []
    requirements: Optional[List[str]] = []
    company_website: Optional[str] = None
    application_deadline: Optional[str] = None


class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    team: Optional[str] = None
    location: Optional[str] = None
    type: Optional[str] = None
    level: Optional[str] = None
    salary_range: Optional[str] = None
    description: Optional[str] = None
    responsibilities: Optional[List[str]] = None
    requirements: Optional[List[str]] = None
    company_website: Optional[str] = None
    application_deadline: Optional[str] = None


class JobResponse(BaseModel):
    id: int
    poster_user_id: Optional[int] = None
    title: str
    company: Optional[str] = None
    team: Optional[str] = None
    location: Optional[str] = None
    type: Optional[str] = None
    level: Optional[str] = None
    salary_range: Optional[str] = None
    description: Optional[str] = None
    responsibilities: Optional[List[str]] = []
    requirements: Optional[List[str]] = []
    is_external: bool = True
    company_website: Optional[str] = None
    application_deadline: Optional[str] = None
    posted_date: Optional[datetime] = None

    model_config = {"from_attributes": True}

from pydantic import BaseModel, EmailStr
from typing import Optional, List, Any, Dict
from datetime import datetime


class EducationalDetails(BaseModel):
    degree: Optional[str] = None
    institution: Optional[str] = None
    year: Optional[str] = None
    field: Optional[str] = None


class UserPublic(BaseModel):
    """Minimal user data returned inside auth responses."""
    id: int
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    country: Optional[str] = None
    avatar_url: Optional[str] = None

    model_config = {"from_attributes": True}


class UserProfile(BaseModel):
    """Full profile — returned by GET /users/me."""
    id: int
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    mobile: Optional[str] = None
    country_code: Optional[str] = None
    dob: Optional[str] = None
    country: Optional[str] = None
    current_status: Optional[str] = None
    years_experience: Optional[str] = None
    current_role: Optional[str] = None
    avatar_url: Optional[str] = None
    educational_details: Optional[EducationalDetails] = None
    skills: Optional[List[str]] = []
    preferred_countries: Optional[List[str]] = []
    prefer_work_or_study: Optional[str] = None
    financial_goals: Optional[str] = None
    loan_capacity: Optional[str] = None
    financial_status: Optional[str] = None
    time_availability: Optional[str] = None
    risk_tolerance: Optional[int] = 5
    work_life_balance: Optional[int] = 5
    lifestyle: Optional[List[str]] = []
    preferred_universities: Optional[List[str]] = []
    preferred_career: Optional[str] = None
    priorities: Optional[List[str]] = []
    open_to_other_countries: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class UserProfileUpdate(BaseModel):
    """All fields optional — used by PUT /users/me."""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    mobile: Optional[str] = None
    country_code: Optional[str] = None
    dob: Optional[str] = None
    country: Optional[str] = None
    current_status: Optional[str] = None
    years_experience: Optional[str] = None
    current_role: Optional[str] = None
    educational_details: Optional[EducationalDetails] = None
    skills: Optional[List[str]] = None
    preferred_countries: Optional[List[str]] = None
    prefer_work_or_study: Optional[str] = None
    financial_goals: Optional[str] = None
    loan_capacity: Optional[str] = None
    financial_status: Optional[str] = None
    time_availability: Optional[str] = None
    risk_tolerance: Optional[int] = None
    work_life_balance: Optional[int] = None
    lifestyle: Optional[List[str]] = None
    preferred_universities: Optional[List[str]] = None
    preferred_career: Optional[str] = None
    priorities: Optional[List[str]] = None
    open_to_other_countries: Optional[str] = None


class UserStats(BaseModel):
    pathways_generated: int = 0
    saved_pathways: int = 0
    countries_evaluated: int = 0
    profile_completion: int = 0
    applications: int = 0

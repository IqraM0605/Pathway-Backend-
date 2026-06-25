from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class PredictRequest(BaseModel):
    """Matches the exact formData payload the frontend OnboardingPage sends."""
    # Personal
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    email: Optional[str] = None
    country: Optional[str] = "India"

    # Education
    educationalDetails: Optional[Dict[str, Any]] = {}

    # Career
    skills: Optional[Any] = []
    currentStatus: Optional[str] = None
    yearsExperience: Optional[Any] = 0
    currentRole: Optional[str] = None

    # Preferences
    preferredCountries: Optional[List[str]] = []
    preferWorkOrStudy: Optional[str] = None
    financialGoals: Optional[str] = None
    loanCapacity: Optional[str] = None
    financialStatus: Optional[str] = None
    timeAvailability: Optional[str] = None
    riskTolerance: Optional[Any] = 5
    workLifeBalance: Optional[Any] = 5
    lifestyle: Optional[List[str]] = []
    preferredUniversities: Optional[List[str]] = []
    preferredCareer: Optional[str] = None
    priorities: Optional[List[str]] = []
    openToOtherCountries: Optional[str] = "Yes, suggest any"


class PredictResponse(BaseModel):
    """Matches exactly what ResultsPage.jsx reads."""
    success: bool
    confidence: str
    mainDecision: str
    results: List[Dict[str, Any]]


class SavePathwayRequest(BaseModel):
    rank: int
    category: str
    type: Optional[str] = None
    country: str
    role: str
    university: Optional[str] = None
    match_score: int
    tag: Optional[str] = None
    tag_color: Optional[str] = None
    summary: Optional[str] = None
    financials: Optional[Dict[str, Any]] = {}
    lifestyle: Optional[Dict[str, Any]] = {}
    alternatives: Optional[List[Dict[str, Any]]] = []
    future_path: Optional[Dict[str, Any]] = None


class SavedPathwayResponse(BaseModel):
    id: int
    rank: int
    category: str
    type: Optional[str] = None
    country: str
    role: str
    university: Optional[str] = None
    match_score: Optional[int] = None
    tag: Optional[str] = None
    tag_color: Optional[str] = None
    summary: Optional[str] = None
    financials: Optional[Dict[str, Any]] = {}
    lifestyle: Optional[Dict[str, Any]] = {}
    alternatives: Optional[List[Dict[str, Any]]] = []
    future_path: Optional[Dict[str, Any]] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

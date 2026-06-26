from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


# =====================================================
# ONBOARDING REQUEST
# =====================================================

class PredictRequest(BaseModel):

    # -----------------------------------------
    # STEP 1
    # Personal
    # -----------------------------------------

    firstName: Optional[str] = None
    lastName: Optional[str] = None
    email: Optional[str] = None
    country: Optional[str] = "India"

    # -----------------------------------------
    # STEP 2
    # Educational Details
    # -----------------------------------------

    highestDegree: Optional[str] = None

    fieldOfStudy: Optional[str] = None

    institutionName: Optional[str] = None

    academicCGPA: Optional[float] = None

    currentStatus: Optional[str] = None

    skills: Optional[List[str]] = []

    # -----------------------------------------
    # STEP 3
    # Career Preferences
    # -----------------------------------------

    currentRole: Optional[str] = None

    preferredCareer: Optional[str] = None

    preferWorkOrStudy: Optional[str] = None

    timeAvailability: Optional[str] = None

    preferredUniversities: Optional[List[str]] = []

    # -----------------------------------------
    # STEP 4
    # Financial
    # -----------------------------------------

    financialGoals: Optional[str] = None

    currentSavings: Optional[str] = None

    loanCapacity: Optional[str] = None

    preferredLoanLenders: Optional[List[str]] = []

    riskTolerance: Optional[int] = 5

    # -----------------------------------------
    # STEP 5
    # Lifestyle
    # -----------------------------------------

    workLifeBalance: Optional[int] = 5

    lifestylePreferences: Optional[List[str]] = []

    # -----------------------------------------
    # STEP 6
    # Country Preferences
    # -----------------------------------------

    preferredCountries: Optional[List[str]] = []

    openToOtherCountries: Optional[str] = "Yes"

    additionalNotes: Optional[str] = None

    # -----------------------------------------
    # STEP 7
    # Priorities
    # -----------------------------------------

    priorities: Optional[List[str]] = []


# =====================================================
# RESPONSE
# =====================================================

class PredictResponse(BaseModel):

    success: bool

    confidence: str

    mainDecision: str

    results: List[Dict[str, Any]]


# =====================================================
# SAVE PATHWAY
# =====================================================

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


# =====================================================
# SAVED RESPONSE
# =====================================================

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

    model_config = {
        "from_attributes": True
    }
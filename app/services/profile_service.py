from typing import Dict


def analyze_profile(student: Dict) -> Dict:
    """
    Converts raw onboarding data into an intelligent profile
    used by the search planner and LLM.
    """

    education = student.get("educationLevel", "")
    cgpa = student.get("cgpa", "")
    field = student.get("fieldOfStudy", "")

    current_status = student.get("currentStatus", "")
    current_role = student.get("currentRole", "")

    preferred_career = student.get("preferredCareer", "")
    career_direction = student.get("careerDirection", "")

    work_or_study = student.get("preferWorkOrStudy", "")

    budget = student.get("loanCapacity", "")
    savings = student.get("currentSavings", "")

    timeline = student.get("timeAvailability", "")

    financial_goal = student.get("financialGoals", "")

    countries = student.get("preferredCountries", [])

    priorities = student.get("priorities", [])

    lifestyle = student.get("lifestyle", [])

    universities = student.get("preferredUniversities", [])

    risk = student.get("riskTolerance", 5)

    # --------------------------
    # Detect profile type
    # --------------------------

    profile_type = "General Student"

    if "career transition" in career_direction.lower():
        profile_type = "Career Switcher"

    elif "pivot" in career_direction.lower():
        profile_type = "Career Switcher"

    elif "study" in work_or_study.lower():
        profile_type = "Higher Studies"

    elif "work" in work_or_study.lower():
        profile_type = "Job Seeker"

    elif "graduate" in current_status.lower():
        profile_type = "Fresh Graduate"

    elif "employed" in current_status.lower():
        profile_type = "Working Professional"

    # --------------------------
    # Budget category
    # --------------------------

    budget_level = "Medium"

    budget_text = str(budget).lower()

    if "5" in budget_text or "10" in budget_text:
        budget_level = "Low"

    elif "30" in budget_text or "40" in budget_text or "50" in budget_text:
        budget_level = "High"

    # --------------------------
    # Return structured profile
    # --------------------------

    return {

        "profileType": profile_type,

        "education": education,

        "cgpa": cgpa,

        "field": field,

        "currentStatus": current_status,

        "currentRole": current_role,

        "preferredCareer": preferred_career,

        "careerDirection": career_direction,

        "workOrStudy": work_or_study,

        "budget": budget,

        "budgetLevel": budget_level,

        "currentSavings": savings,

        "timeline": timeline,

        "financialGoal": financial_goal,

        "preferredCountries": countries,

        "priorities": priorities,

        "lifestyle": lifestyle,

        "preferredUniversities": universities,

        "riskTolerance": risk

    }
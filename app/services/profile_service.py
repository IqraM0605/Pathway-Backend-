"""
profile_service.py

Creates a structured profile from onboarding data.
Used by the AI search planner.
"""


def analyze_profile(student):

    education = student.get("educationalDetails", {})

    # ----------------------------
    # Education
    # ----------------------------

    degree = education.get("highestEducation", "")

    field = education.get("fieldOfStudy", "")

    cgpa = (
        education.get("cgpa")
        or education.get("gpa")
        or ""
    )

    institution = education.get("institution", "")

    # ----------------------------
    # Career
    # ----------------------------

    preferred_career = student.get("preferredCareer", "")

    current_role = student.get("currentRole", "")

    current_status = student.get("currentStatus", "")

    years_experience = student.get("yearsExperience", 0)

    skills = student.get("skills", [])

    # ----------------------------
    # Preferences
    # ----------------------------

    preferred_countries = student.get(
        "preferredCountries",
        []
    )

    preferred_universities = student.get(
        "preferredUniversities",
        []
    )

    study_or_work = student.get(
        "preferWorkOrStudy",
        ""
    )

    financial_goal = student.get(
        "financialGoals",
        ""
    )

    budget = student.get(
        "loanCapacity",
        ""
    )

    priorities = student.get(
        "priorities",
        []
    )

    lifestyle = student.get(
        "lifestyle",
        []
    )

    risk = student.get(
        "riskTolerance",
        5
    )

    timeline = student.get(
        "timeAvailability",
        ""
    )

    # ----------------------------
    # Detect Career Direction
    # ----------------------------

    career_direction = "Undecided"

    if study_or_work:

        value = study_or_work.lower()

        if "study" in value:
            career_direction = "Higher Education"

        elif "work" in value:
            career_direction = "Job Abroad"

    if current_role and preferred_career:

        if current_role.lower() != preferred_career.lower():
            career_direction = "Career Transition"

    # ----------------------------
    # Profile Dictionary
    # ----------------------------

    profile = {

        "degree": degree,

        "field": field,

        "cgpa": cgpa,

        "institution": institution,

        "preferred_career": preferred_career,

        "current_profession": current_role,

        "current_status": current_status,

        "years_experience": years_experience,

        "skills": skills,

        "preferred_country": preferred_countries[0]
        if preferred_countries else "",

        "preferred_countries": preferred_countries,

        "preferred_university": preferred_universities[0]
        if preferred_universities else "",

        "preferred_universities": preferred_universities,

        "study_or_work": study_or_work,

        "financial_goal": financial_goal,

        "budget": budget,

        "timeline": timeline,

        "risk": risk,

        "priorities": priorities,

        "lifestyle": lifestyle,

        "career_direction": career_direction
    }

    return profile
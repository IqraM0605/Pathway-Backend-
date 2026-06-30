from app.services.llama_service import get_recommendation

student = {

    # -----------------------------
    # PERSONAL
    # -----------------------------

    "firstName": "Iqra",
    "lastName": "Mulla",
    "country": "India",

    # -----------------------------
    # EDUCATION
    # -----------------------------

    "highestEducation": "Bachelor's Degree",

    "fieldOfStudy": "Computer Engineering",

    "cgpa": 8.7,

    "institution": "Mumbai University",

    "currentStatus": "Final Year Student",

    # -----------------------------
    # SKILLS
    # -----------------------------

    "skills": [
        "Python",
        "Machine Learning",
        "Artificial Intelligence",
        "Data Structures",
        "Deep Learning",
        "SQL",
        "FastAPI"
    ],

    # -----------------------------
    # CAREER
    # -----------------------------

    "currentRole": "Student",

    "preferredCareer": "Human Resources Manager",

    "careerDirection": "Career Transition",

    "preferWorkOrStudy": "Work + Study",

    "timeAvailability": "1-2 Years",

    "preferredUniversities": [
        "University of Toronto",
        "TU Munich"
    ],

    # -----------------------------
    # FINANCIAL
    # -----------------------------

    "financialGoals": "High Salary",

    "currentSavings": "5-10 Lakhs",

    "loanCapacity": "15 Lakhs",

    "preferredLoanType": "Education Loan",

    "riskTolerance": 7,

    # -----------------------------
    # LIFESTYLE
    # -----------------------------

    "workLifeBalance": 8,

    "lifestyle": [

        "Safety First",

        "Good Work Life Balance",

        "English Speaking",

        "Networking",

        "Public Transport"

    ],

    # -----------------------------
    # COUNTRIES
    # -----------------------------

    "preferredCountries": [

        "United states",

        "Germany",

        "Australia"

    ],

    "openToOtherCountries": True,

    # -----------------------------
    # PRIORITIES
    # -----------------------------

    "priorities": [

        "High Salary",

        "ROI",

        "PR Opportunities",

        "Safety",

        "Career Growth"

    ]

}

print(get_recommendation(student))
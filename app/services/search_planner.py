from typing import Dict, List


def build_search_queries(profile: Dict) -> List[str]:

    queries = []

    career = profile.get("preferredCareer", "")
    field = profile.get("field", "")
    countries = profile.get("preferredCountries", [])
    work = profile.get("workOrStudy", "")
    profile_type = profile.get("profileType", "")
    priorities = profile.get("priorities", [])
    financial_goal = profile.get("financialGoal", "")
    budget = profile.get("budgetLevel", "")
    timeline = profile.get("timeline", "")
    lifestyle = profile.get("lifestyle", [])

    # -----------------------------------
    # Core Career Searches
    # -----------------------------------

    queries.extend([
        f"{career} jobs demand by country 2026",
        f"{career} average salary by country 2026",
        f"{career} future outlook 2030",
        f"best countries for {career}",
        f"{career} shortage occupation list"
    ])

    # -----------------------------------
    # Study Searches
    # -----------------------------------

    if "study" in work.lower():

        queries.extend([
            f"best universities for {career}",
            f"{career} master's scholarships",
            f"{career} tuition fees by country",
            f"{career} post study work visa",
            f"{career} graduate employability"
        ])

    # -----------------------------------
    # Work Searches
    # -----------------------------------

    if "work" in work.lower():

        queries.extend([
            f"{career} hiring countries",
            f"{career} work visa",
            f"{career} immigration pathways",
            f"{career} PR opportunities",
            f"{career} work permit"
        ])

    # -----------------------------------
    # Career Switch
    # -----------------------------------

    if profile_type == "Career Switcher":

        queries.extend([
            f"{field} to {career} career transition",
            f"{career} conversion master's",
            f"{career} bootcamps",
            f"{career} beginner roadmap",
            f"countries accepting career changers in {career}"
        ])

    # -----------------------------------
    # Budget
    # -----------------------------------

    if budget == "Low":

        queries.extend([
            f"affordable countries for {career}",
            f"cheap universities for {career}",
            f"{career} scholarships",
            f"low cost living countries"
        ])

    # -----------------------------------
    # Financial Goal
    # -----------------------------------

    if financial_goal:

        queries.append(
            f"best ROI countries for {career}"
        )

    # -----------------------------------
    # Timeline
    # -----------------------------------

    if timeline:

        queries.append(
            f"fastest study to work pathway {career}"
        )

    # -----------------------------------
    # Lifestyle
    # -----------------------------------

    for item in lifestyle:

        queries.append(
            f"best countries {item} for professionals"
        )

    # -----------------------------------
    # Priorities
    # -----------------------------------

    priority_map = {
        "Safety & Crime Rates":
            "safest countries for international students",

        "Work Life Balance":
            "best work life balance countries",

        "Financial Goals":
            f"highest paying countries for {career}",

        "Staying in My Financial Budget":
            f"affordable countries for {career}",

        "Life Style & Happiness Index":
            "happiest countries",

        "Changing Careers":
            f"career transition opportunities {career}",

        "Preferred Country":
            "best immigration countries",

        "Staying in My Timeline":
            f"fastest immigration pathways {career}"
    }

    for priority in priorities:

        if priority in priority_map:

            queries.append(priority_map[priority])

    # -----------------------------------
    # Preferred Countries
    # -----------------------------------

    for country in countries:

        queries.extend([
            f"{career} jobs in {country}",
            f"{career} salary in {country}",
            f"{country} immigration",
            f"{country} universities"
        ])

    # -----------------------------------
    # Remove duplicates
    # -----------------------------------

    unique = []

    seen = set()

    for q in queries:

        if q not in seen:

            unique.append(q)

            seen.add(q)

    return unique
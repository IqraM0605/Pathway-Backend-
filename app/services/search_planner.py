"""
search_planner.py

Creates intelligent search queries based on the student's
profile and career goals.

This is the brain behind Tavily search.
"""

from typing import List


def build_search_queries(profile) -> List[str]:

    queries = []

    # ----------------------------
    # Basic Information
    # ----------------------------

    career = profile.get("preferred_career", "")
    country = profile.get("preferred_country", "")
    university = profile.get("preferred_university", "")
    study_or_work = profile.get("study_or_work", "")
    budget = profile.get("budget", "")
    timeline = profile.get("timeline", "")
    current_profession = profile.get("current_profession", "")
    career_direction = profile.get("career_direction", "")

    # ----------------------------
    # Career Searches
    # ----------------------------

    if career:

        queries.extend([

            f"{career} jobs worldwide 2026",

            f"{career} demand by country",

            f"{career} highest paying countries",

            f"{career} future demand OECD",

            f"{career} salary comparison by country",

            f"{career} hiring trends",

            f"{career} labour shortage countries",

            f"{career} remote work opportunities"

        ])

    # ----------------------------
    # Country Searches
    # ----------------------------

    if country:

        queries.extend([

            f"{country} economy outlook 2026",

            f"{country} recession latest",

            f"{country} inflation rate",

            f"{country} unemployment rate",

            f"{country} GDP growth forecast",

            f"{country} cost of living",

            f"{country} average rent",

            f"{country} tax rate",

            f"{country} healthcare ranking",

            f"{country} safety ranking",

            f"{country} happiness index",

            f"{country} quality of life"

        ])

    # ----------------------------
    # Visa Searches
    # ----------------------------

    if country:

        queries.extend([

            f"{country} student visa updates",

            f"{country} work visa updates",

            f"{country} immigration policy",

            f"{country} permanent residency pathway",

            f"{country} PR latest rules",

            f"{country} visa processing time",

            f"{country} visa rejection rate"

        ])

    # ----------------------------
    # University Searches
    # ----------------------------

    if university:

        queries.extend([

            f"{university} QS ranking",

            f"{university} graduate salary",

            f"{university} scholarships",

            f"{university} employability ranking",

            f"{university} tuition fees",

            f"{university} student satisfaction"

        ])

    # ----------------------------
    # Better Universities
    # ----------------------------

    if career:

        queries.append(

            f"best universities for {career}"

        )

    # ----------------------------
    # Country Comparison
    # ----------------------------

    if career:

        queries.extend([

            f"best countries for {career}",

            f"top countries hiring {career}",

            f"highest salary countries for {career}",

            f"best immigration countries for {career}"

        ])

    # ----------------------------
    # Career Transition
    # ----------------------------

    if career_direction == "Career Transition":

        queries.extend([

            f"career transition to {career}",

            f"countries supporting career change",

            f"fastest growing {career} careers",

            f"{career} reskilling opportunities"

        ])

    # ----------------------------
    # Study Abroad
    # ----------------------------

    if study_or_work.lower() == "study":

        queries.extend([

            "best student countries",

            "highest scholarship countries",

            "cheapest universities",

            "highest graduate employability",

            "best post study work visa"

        ])

    # ----------------------------
    # Work Abroad
    # ----------------------------

    if study_or_work.lower() == "work":

        queries.extend([

            "best work visa countries",

            "highest paying countries",

            "countries with labour shortage",

            "countries hiring international professionals",

            "easy PR countries"

        ])

    # ----------------------------
    # Budget
    # ----------------------------

    if budget:

        queries.extend([

            f"countries under budget {budget}",

            "affordable countries for international students",

            "lowest tuition countries",

            "lowest cost of living countries"

        ])

    # ----------------------------
    # Timeline
    # ----------------------------

    if timeline:

        queries.append(

            f"countries accepting applications {timeline}"

        )

    # ----------------------------
    # Current Profession
    # ----------------------------

    if current_profession:

        queries.extend([

            f"{current_profession} international demand",

            f"{current_profession} licensing requirements abroad"

        ])

    # ----------------------------
    # Global Reports
    # ----------------------------

    queries.extend([

        "OECD future jobs report",

        "World Economic Forum future of jobs",

        "QS World University Rankings",

        "Times Higher Education Rankings",

        "World Bank economy report",

        "IMF economic outlook",

        "Numbeo cost of living index"

    ])

    # ----------------------------
    # Remove duplicates
    # ----------------------------

    unique = []

    seen = set()

    for query in queries:

        query = query.strip()

        if query.lower() not in seen:

            seen.add(query.lower())

            unique.append(query)

    return unique
"""
search_optimizer.py

Optimizes search queries before sending them to Tavily.

Goals:
- Remove duplicates
- Remove weak queries
- Prioritize high-value searches
- Limit total Tavily searches
"""


from typing import List


MAX_SEARCHES = 25


HIGH_PRIORITY_KEYWORDS = [

    "salary",

    "jobs",

    "hiring",

    "demand",

    "visa",

    "immigration",

    "pr",

    "economy",

    "inflation",

    "recession",

    "gdp",

    "housing",

    "cost of living",

    "scholarships",

    "universities",

    "ranking",

    "future jobs",

    "oecd",

    "world bank",

    "imf",

    "labour shortage"

]


LOW_PRIORITY_KEYWORDS = [

    "happiness",

    "healthcare",

    "quality of life",

    "student satisfaction"

]


def score_query(query: str):

    score = 0

    query = query.lower()

    for keyword in HIGH_PRIORITY_KEYWORDS:

        if keyword in query:

            score += 10

    for keyword in LOW_PRIORITY_KEYWORDS:

        if keyword in query:

            score += 2

    return score


def optimize_queries(profile, queries: List[str]) -> List[str]:

    unique = []

    seen = set()

    for query in queries:

        query = query.strip()

        if not query:

            continue

        if query.lower() in seen:

            continue

        seen.add(query.lower())

        unique.append(query)

    scored = []

    for query in unique:

        scored.append(

            (

                score_query(query),

                query

            )

        )

    scored.sort(

        key=lambda x: x[0],

        reverse=True

    )

    optimized = [

        q

        for score, q in scored

    ]

    # Always keep country comparison searches
    important = []

    country = profile.get("preferred_country", "")

    if country:

        important.append(

            f"{country} recession latest"

        )

        important.append(

            f"{country} inflation rate"

        )

        important.append(

            f"{country} work visa updates"

        )

        important.append(

            f"{country} immigration policy"

        )

        important.append(

            f"{country} job market"

        )

    final = []

    seen = set()

    for query in important + optimized:

        if query.lower() not in seen:

            seen.add(query.lower())

            final.append(query)

    return final[:MAX_SEARCHES]
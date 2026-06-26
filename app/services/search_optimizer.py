from typing import List, Dict


MAX_SEARCHES = 12


def optimize_queries(profile: Dict, queries: List[str]) -> List[str]:
    """
    Prioritize the most valuable searches
    while keeping Tavily usage low.
    """

    priorities = [p.lower() for p in profile.get("priorities", [])]

    scored = []

    for query in queries:

        score = 1

        q = query.lower()

        # Career related
        if "salary" in q:
            score += 8

        if "job" in q:
            score += 8

        if "demand" in q:
            score += 8

        if "visa" in q:
            score += 7

        if "immigration" in q:
            score += 7

        if "pr" in q:
            score += 7

        if "scholarship" in q:
            score += 6

        if "university" in q:
            score += 6

        if "roi" in q:
            score += 6

        if "cost" in q:
            score += 6

        if "living" in q:
            score += 6

        if "future" in q:
            score += 6

        if "skills" in q:
            score += 5

        if "healthcare" in q:
            score += 4

        if "safety" in q:
            score += 4

        if "work life" in q:
            score += 4

        # User priorities

        if "salary" in priorities and "salary" in q:
            score += 15

        if "roi" in priorities and "roi" in q:
            score += 15

        if "pr" in priorities and ("visa" in q or "immigration" in q):
            score += 15

        if "budget" in priorities and (
            "cost" in q or "living" in q or "tuition" in q
        ):
            score += 15

        if "safety" in priorities and "safety" in q:
            score += 15

        if "work life balance" in priorities and "work life" in q:
            score += 15

        scored.append((score, query))

    scored.sort(reverse=True)

    final_queries = []

    seen = set()

    for score, query in scored:

        if query not in seen:

            final_queries.append(query)

            seen.add(query)

        if len(final_queries) >= MAX_SEARCHES:

            break

    return final_queries
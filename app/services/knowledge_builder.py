from collections import defaultdict


def build_knowledge_base(search_results):
    """
    Converts Tavily search results into structured knowledge
    for the LLM.

    Input:
        search_results -> List[dict]

    Output:
        {
            "salary": [...],
            "economy": [...],
            "visa": [...],
            ...
            "sources": [...]
        }
    """

    knowledge = defaultdict(list)
    sources = []

    if not search_results:
        knowledge["sources"] = []
        return dict(knowledge)

    for result in search_results:

        if not isinstance(result, dict):
            continue

        title = str(result.get("title", ""))
        content = str(result.get("content", ""))
        url = str(result.get("url", ""))

        combined = f"{title}\n{content}"
        text = combined.lower()

        # -------------------------
        # Store source
        # -------------------------

        if url:
            sources.append({
                "title": title,
                "url": url
            })

        # -------------------------
        # Salary
        # -------------------------

        if any(word in text for word in [
            "salary",
            "pay",
            "income",
            "wage",
            "earn"
        ]):
            knowledge["salary"].append(combined)

        # -------------------------
        # Universities
        # -------------------------

        if any(word in text for word in [
            "university",
            "college",
            "ranking",
            "qs",
            "education"
        ]):
            knowledge["universities"].append(combined)

        # -------------------------
        # Scholarships
        # -------------------------

        if "scholarship" in text:
            knowledge["scholarships"].append(combined)

        # -------------------------
        # Visa
        # -------------------------

        if any(word in text for word in [
            "visa",
            "immigration",
            "permit"
        ]):
            knowledge["visa"].append(combined)

        # -------------------------
        # PR
        # -------------------------

        if any(word in text for word in [
            "permanent residence",
            "permanent residency",
            "pr pathway",
            "residency"
        ]):
            knowledge["pr"].append(combined)

        # -------------------------
        # Economy
        # -------------------------

        if any(word in text for word in [
            "economy",
            "inflation",
            "gdp",
            "recession",
            "interest rate",
            "housing",
            "cost of living"
        ]):
            knowledge["economy"].append(combined)

        # -------------------------
        # Job Market
        # -------------------------

        if any(word in text for word in [
            "job",
            "employment",
            "hiring",
            "market",
            "career",
            "labour",
            "labor",
            "demand",
            "layoffs"
        ]):
            knowledge["job_market"].append(combined)

    # Remove duplicate sources
    unique_sources = []
    seen = set()

    for src in sources:
        if src["url"] not in seen:
            seen.add(src["url"])
            unique_sources.append(src)

    knowledge["sources"] = unique_sources

    return dict(knowledge)
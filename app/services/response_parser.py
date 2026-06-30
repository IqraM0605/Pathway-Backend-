"""
response_parser.py

Normalizes the LLM JSON response so the frontend always
receives the same structure.
"""

from copy import deepcopy


DEFAULT_RESPONSE = {
    "success": True,
    "confidence": 0,
    "recommendations": [],
    "country_comparison": [],
    "better_universities": [],
    "sources": []
}


def normalize_recommendation(rec):

    return {
        "rank": rec.get("rank", 0),

        "country": rec.get("country", ""),

        "match_score": rec.get("match_score", 0),

        "study_path": rec.get("study_path", ""),

        "career_path": rec.get("career_path", ""),

        "salary": (
            rec.get("salary")
            or rec.get("expected_salary")
            or ""
        ),

        "tuition": rec.get("tuition", ""),

        "living_cost": (
            rec.get("living_cost")
            or rec.get("cost_of_living")
            or ""
        ),

        "roi": rec.get("roi", ""),

        "timeline": rec.get("timeline", ""),

        "visa_difficulty": rec.get("visa_difficulty", ""),

        "pr_opportunity": rec.get("pr_opportunity", ""),

        "economic_outlook": rec.get("economic_outlook", ""),

        "inflation": rec.get("inflation", ""),

        "job_market": rec.get("job_market", ""),

        "risks": rec.get("risks", ""),

        "reason": rec.get("reason", "")
    }


def parse_llm_response(llm_json):

    response = deepcopy(DEFAULT_RESPONSE)

    response["success"] = llm_json.get("success", True)

    response["confidence"] = llm_json.get("confidence", 90)

    response["sources"] = llm_json.get("sources", [])

    response["country_comparison"] = llm_json.get(
        "country_comparison",
        []
    )

    response["better_universities"] = llm_json.get(
        "better_universities",
        []
    )

    recommendations = llm_json.get(
        "recommendations",
        []
    )

    normalized = []

    for rec in recommendations:
        normalized.append(
            normalize_recommendation(rec)
        )

    response["recommendations"] = normalized

    return response
import requests

from .profile_service import analyze_profile
from .search_planner import build_search_queries
from .search_optimizer import optimize_queries
from .search_service import search_multiple_queries

OLLAMA_URL = "http://localhost:11434/api/generate"


def get_recommendation(student_data):

    # STEP 1 - Analyze profile
    profile = analyze_profile(student_data)

    # STEP 2 - Build search queries
    queries = build_search_queries(profile)

    # STEP 3 - Optimize search queries
    queries = optimize_queries(profile, queries)

    print("\n========== SEARCH QUERIES ==========\n")
    for q in queries:
        print("-", q)
    print("\n====================================\n")

    # STEP 4 - Web Search
    market_data = search_multiple_queries(queries)

    print("\n========== MARKET DATA ==========\n")
    print(market_data)
    print("\n=================================\n")

    # STEP 5 - Prompt
    prompt = f"""
You are GlobalPathways AI.

You are an international education, immigration and career consultant.

Never guess.

Always use the provided web search information.

------------------------------------------------

STUDENT PROFILE

{student_data}

------------------------------------------------

ANALYZED PROFILE

{profile}

------------------------------------------------

LATEST WEB SEARCH DATA

{market_data}

------------------------------------------------

YOUR TASK

Recommend the BEST THREE COUNTRIES for this user.

The recommendation MUST depend on:

- Education
- Academic CGPA / GPA
- Current Profession
- Current Status
- Preferred Career
- Career Direction
- Study or Work Preference
- Budget
- Financial Goal
- Timeline
- Lifestyle Preferences
- Risk Tolerance
- Preferred Countries
- Priorities
- Latest Job Market
- Latest Salary Trends
- Latest Immigration Rules
- Latest University Rankings
- Latest Cost of Living
- Latest Scholarships
- Latest Work Visa Policies
- Latest PR Opportunities

------------------------------------------------

IMPORTANT

Do NOT simply recommend USA every time.

Use the student's priorities.

If the user wants Career Transition,
recommend countries suitable for career transitions.

If the user wants Higher Studies,
recommend the best study destinations.

If the user wants Job Abroad,
recommend countries with the highest hiring demand.

If the budget is low,
recommend affordable countries.

If ROI is important,
prioritize ROI.

If Safety is important,
prioritize safety.

If Work-Life Balance is important,
prioritize work-life balance.

If PR is important,
prioritize immigration-friendly countries.

------------------------------------------------

OUTPUT FORMAT

Rank 1

Country

Match Score

Study Path

Career Path

Estimated Tuition

Estimated Living Cost

Expected Salary

ROI

Risk

PR Opportunities

Timeline

Reasoning

------------------------------------

Rank 2

Country

Match Score

Study Path

Career Path

Estimated Tuition

Estimated Living Cost

Expected Salary

ROI

Risk

PR Opportunities

Timeline

Reasoning

------------------------------------

Rank 3

Country

Match Score

Study Path

Career Path

Estimated Tuition

Estimated Living Cost

Expected Salary

ROI

Risk

PR Opportunities

Timeline

Reasoning

------------------------------------

Finally provide a comparison table including:

Country

Tuition

Salary

ROI

Risk

PR

Overall Winner

Use only recent web search information.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.1:8b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]
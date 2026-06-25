import requests
from .search_service import search_market_data

OLLAMA_URL = "http://localhost:11434/api/generate"


def get_recommendation(student_data):

    career = student_data.get("preferredCareer", "")

    # Search live market data
    search1 = search_market_data(
        f"{career} job demand by country"
    )

    search2 = search_market_data(
        f"{career} average salary by country"
    )

    search3 = search_market_data(
        "best immigration countries for skilled workers"
    )

    search4 = search_market_data(
        f"{career} future outlook 2030"
    )

    # Extract useful content only
    market_data = ""

    for item in search1[:3]:
        market_data += item.get("content", "") + "\n"

    for item in search2[:3]:
        market_data += item.get("content", "") + "\n"

    for item in search3[:3]:
        market_data += item.get("content", "") + "\n"

    for item in search4[:3]:
        market_data += item.get("content", "") + "\n"

    # Debug print
    print("========== MARKET DATA ==========")
    print(market_data[:3000])
    print("=================================")

    prompt = f"""
You are a world-class international career advisor.

Student Profile:
{student_data}

Market Data:
{market_data}

IMPORTANT:

Use ONLY the market data provided.

Do not invent facts.

Rank countries based on:

- Job demand
- Salary
- Immigration friendliness
- Future outlook
- ROI

Output exactly:

Rank 1:
Country:
Match Score:
Study Path:
Career Path:
Cost:
Expected Salary:
ROI:
Risk:
PR:
Timeline:
Reasoning:

Rank 2:
Country:
Match Score:
Study Path:
Career Path:
Cost:
Expected Salary:
ROI:
Risk:
PR:
Timeline:
Reasoning:

Rank 3:
Country:
Match Score:
Study Path:
Career Path:
Cost:
Expected Salary:
ROI:
Risk:
PR:
Timeline:
Reasoning:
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
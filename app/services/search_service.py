import os
import requests
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def search_market_data(query):

    if not TAVILY_API_KEY:
        print("❌ TAVILY_API_KEY not found.")
        return []

    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "advanced",
        "max_results": 5
    }

    try:

        response = requests.post(
            url,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        return data.get("results", [])

    except Exception as e:

        print("Search Error:", e)

        return []


def search_multiple_queries(queries):

    all_results = []

    for query in queries:

        print(f"\nSearching: {query}")

        results = search_market_data(query)

        all_results.extend(results)

    return all_results
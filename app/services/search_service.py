from tavily import TavilyClient

API_KEY = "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"

client = TavilyClient(api_key=API_KEY)

def search_market_data(query):
    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    return response["results"]
from app.services.search_service import search_market_data

results = search_market_data(
    "Best countries for AI Engineers in 2026 job market demand"
)

for r in results:
    print(r["title"])
    print(r["url"])
    print(r["content"])
    print("-" * 50)
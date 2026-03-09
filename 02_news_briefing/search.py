"""
Fetches recent news articles per topic using Tavily.
"""
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv("../.env")

DEPTH_CONFIG = {
    "quick":    3,
    "standard": 5,
    "deep":     8,
}


def fetch_news(topics: list[str], depth: str) -> dict[str, list[dict]]:
    """
    Fetches recent news for each topic.

    Returns:
        Dict mapping topic -> list of articles {title, url, content}
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not set in .env")

    client = TavilyClient(api_key=api_key)
    max_results = DEPTH_CONFIG.get(depth, 3)
    results = {}

    for topic in topics:
        response = client.search(
            query=topic,
            max_results=max_results,
            topic="news",
            days=1,
        )
        articles = [
            {
                "title": r.get("title", ""),
                "url": r["url"],
                "content": r.get("content", ""),
            }
            for r in response.get("results", [])
        ]
        results[topic] = articles

    return results

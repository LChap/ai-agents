"""
Searches for arguments for each subject using Tavily.
Searches by subject name rather than topic phrasing for neutral results.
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


def fetch_arguments(subject_a: str, subject_b: str, depth: str) -> dict[str, list[dict]]:
    """
    Searches for sources supporting each subject independently.

    Returns:
        Dict keyed by subject name, each a list of articles.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not set in .env")

    client = TavilyClient(api_key=api_key)
    max_results = DEPTH_CONFIG.get(depth, 3)

    results = {}
    for subject in [subject_a, subject_b]:
        query = f"benefits and advantages of {subject}"
        response = client.search(query=query, max_results=max_results)
        results[subject] = [
            {
                "title": r.get("title", ""),
                "url": r["url"],
                "content": r.get("content", ""),
            }
            for r in response.get("results", [])
        ]

    return results

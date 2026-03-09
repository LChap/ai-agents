"""
Search agent: generates queries with Groq, fetches results with Tavily.
"""
import os
import sys
import json
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

DEPTH_CONFIG = {
    "quick":    {"queries": 2, "results_per_query": 2},  # ~3-4 sources
    "standard": {"queries": 3, "results_per_query": 3},  # ~6-8 sources
    "deep":     {"queries": 4, "results_per_query": 4},  # ~10+ sources
}


def generate_queries(topic: str, depth: str) -> list[str]:
    """Use Groq to generate diverse search queries for the topic."""
    n = DEPTH_CONFIG[depth]["queries"]
    client = get_groq_client()

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=300,
        messages=[
            {
                "role": "system",
                "content": (
                    "You generate search queries for research. "
                    f"Return exactly {n} distinct queries as a JSON array of strings. "
                    "Cover different angles of the topic. No explanation, just the JSON array."
                ),
            },
            {"role": "user", "content": f"Topic: {topic}"},
        ],
    )

    raw = response.choices[0].message.content.strip()
    # Extract JSON array from response
    start, end = raw.find("["), raw.rfind("]") + 1
    queries = json.loads(raw[start:end])
    return queries[:n]


def search_web(queries: list[str], depth: str) -> list[dict]:
    """Run each query through Tavily and return deduplicated results."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not set in .env")

    client = TavilyClient(api_key=api_key)
    n = DEPTH_CONFIG[depth]["results_per_query"]
    seen_urls = set()
    results = []

    for query in queries:
        response = client.search(query=query, max_results=n)
        for r in response.get("results", []):
            if r["url"] not in seen_urls:
                seen_urls.add(r["url"])
                results.append({
                    "url": r["url"],
                    "title": r.get("title", ""),
                    "content": r.get("content", ""),  # Tavily provides a snippet
                })

    return results

"""
Fetches and cleans text from web pages.
Falls back to Tavily's snippet if scraping fails.
"""
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (research-agent/1.0)"}
MAX_CHARS = 4000  # Keep per-source text manageable


def fetch_page(url: str, fallback_snippet: str = "") -> str:
    """Returns cleaned text from a URL, or the fallback snippet on failure."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=8)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Remove noise
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)
        # Collapse whitespace
        text = " ".join(text.split())
        return text[:MAX_CHARS]

    except Exception:
        return fallback_snippet[:MAX_CHARS]

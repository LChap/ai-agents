"""
Scores source reliability based on domain.
"""
from urllib.parse import urlparse

# Known high-reliability domains
HIGH_DOMAINS = {
    "nih.gov", "pubmed.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov",
    "who.int", "cdc.gov", "fda.gov", "nasa.gov",
    "nature.com", "science.org", "thelancet.com", "nejm.org",
    "mayoclinic.org", "clevelandclinic.org", "hopkinsmedicine.org",
    "scholar.google.com", "jstor.org", "pubmed.gov",
}

# Known medium-reliability domains
MEDIUM_DOMAINS = {
    "healthline.com", "webmd.com", "medicalnewstoday.com",
    "scientificamerican.com", "theatlantic.com", "bbc.com", "bbc.co.uk",
    "reuters.com", "apnews.com", "nytimes.com", "washingtonpost.com",
    "britannica.com", "wikipedia.org",
}


def score_source(url: str) -> dict:
    """
    Returns a reliability score and label for a given URL.

    Returns:
        dict with keys: label ("High"/"Medium"/"Low"), reason, emoji
    """
    try:
        hostname = urlparse(url).hostname or ""
        hostname = hostname.replace("www.", "")
    except Exception:
        return {"label": "Low", "reason": "Could not parse URL", "emoji": "[Low]"}

    # Check exact domain match
    if hostname in HIGH_DOMAINS:
        return {"label": "High", "reason": f"Known high-reliability source ({hostname})", "emoji": "[High]"}
    if hostname in MEDIUM_DOMAINS:
        return {"label": "Medium", "reason": f"Established outlet ({hostname})", "emoji": "[Medium]"}

    # Check TLD
    if hostname.endswith(".gov"):
        return {"label": "High", "reason": "Government domain (.gov)", "emoji": "[High]"}
    if hostname.endswith(".edu"):
        return {"label": "High", "reason": "Academic institution (.edu)", "emoji": "[High]"}
    if hostname.endswith(".org"):
        return {"label": "Medium", "reason": "Non-profit or organization (.org)", "emoji": "[Medium]"}

    return {"label": "Low", "reason": f"Unverified commercial source ({hostname})", "emoji": "[Low]"}

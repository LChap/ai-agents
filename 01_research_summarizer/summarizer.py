"""
Per-source summarizer using Groq (fast, free).
"""
import sys
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL


def summarize_source(title: str, url: str, text: str, topic: str) -> str:
    """Summarize a single source in relation to the research topic."""
    if not text.strip():
        return "No usable content found."

    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=300,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a research assistant. Summarize the provided source text "
                    "in 3-5 sentences, focusing only on what is relevant to the research topic. "
                    "Be factual and concise."
                ),
            },
            {
                "role": "user",
                "content": f"Research topic: {topic}\n\nSource: {title}\n\n{text}",
            },
        ],
    )
    return response.choices[0].message.content.strip()

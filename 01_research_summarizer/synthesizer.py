"""
Final synthesis using Groq — produces the polished research report.
"""
import sys
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL


def synthesize(topic: str, sources: list[dict]) -> str:
    """
    Takes the topic and per-source summaries, returns a full markdown report.
    Each source dict has: title, url, summary, credibility
    """
    sources_text = "\n\n".join(
        (
            f"Source {i+1}: {s['title']}\n"
            f"URL: {s['url']}\n"
            f"Reliability: {s['credibility']['label']} — {s['credibility']['reason']}\n"
            f"Summary: {s['summary']}"
        )
        for i, s in enumerate(sources)
    )

    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=1500,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a research analyst. Write clear, well-structured research reports in markdown. "
                    "When citing findings, prioritize and note High reliability sources over Medium or Low ones."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Based on the source summaries below, write a research report on: '{topic}'.\n\n"
                    "Use these exact sections:\n"
                    "## Overview\n"
                    "## Key Findings\n"
                    "(Note the reliability of sources when presenting findings)\n"
                    "## Conclusion\n\n"
                    f"{sources_text}"
                ),
            },
        ],
    )

    report_body = response.choices[0].message.content.strip()

    # Append a formatted source credibility table
    source_table = _build_source_table(sources)
    return f"{report_body}\n\n{source_table}"


def _build_source_table(sources: list[dict]) -> str:
    lines = [
        "## Sources",
        "",
        "| # | Source | Reliability |",
        "|---|--------|-------------|",
    ]
    for i, s in enumerate(sources):
        label = s["credibility"]["label"]
        title = s["title"][:50] if s["title"] else s["url"]
        url = s["url"]
        lines.append(f"| {i+1} | [{title}]({url}) | {label} |")
    return "\n".join(lines)

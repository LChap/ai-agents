"""
Builds the case for each subject using Groq.
Runs both in parallel for efficiency.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL


def _build_case(subject: str, topic: str, articles: list[dict]) -> str:
    """Builds a persuasive argument for a subject using the provided articles."""
    sources = "\n".join(
        f"- {a['title']}: {a['content'][:300]} (Source: {a['url']})"
        for a in articles
    )

    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=600,
        messages=[
            {
                "role": "system",
                "content": (
                    f"You are a debate champion arguing in favor of '{subject}' in the context "
                    f"of the debate: '{topic}'. Build a compelling, well-structured case using "
                    "the provided sources. Present 3-4 strong arguments with evidence. "
                    "Use markdown formatting. Cite sources inline as markdown links."
                ),
            },
            {
                "role": "user",
                "content": f"Sources:\n{sources}",
            },
        ],
    )
    return response.choices[0].message.content.strip()


def build_cases_parallel(
    topic: str,
    subject_a: str,
    subject_b: str,
    articles: dict[str, list[dict]],
) -> dict[str, str]:
    """
    Builds cases for both subjects simultaneously using parallel threads.

    Returns:
        Dict keyed by subject name containing the argument text.
    """
    with ThreadPoolExecutor(max_workers=2) as executor:
        future_a = executor.submit(_build_case, subject_a, topic, articles[subject_a])
        future_b = executor.submit(_build_case, subject_b, topic, articles[subject_b])

        case_a = future_a.result()
        case_b = future_b.result()

    return {subject_a: case_a, subject_b: case_b}

"""
Extracts the two subjects from a debate topic using Groq.
Ensures searches are neutral regardless of how the topic is phrased.
"""
import json
import sys
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL


def extract_subjects(topic: str) -> tuple[str, str]:
    """
    Identifies the two subjects being compared in a topic.

    Example:
        "antigravity is better than VSCode" -> ("antigravity", "Visual Studio Code")
        "VSCode is better than antigravity" -> ("antigravity", "Visual Studio Code")

    Returns:
        Tuple of (subject_a, subject_b) in consistent order.
    """
    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=100,
        messages=[
            {
                "role": "system",
                "content": (
                    "You extract the two subjects being compared in a debate topic. "
                    "Return ONLY a JSON object with keys 'subject_a' and 'subject_b'. "
                    "Order them alphabetically to ensure consistency regardless of phrasing. "
                    "No explanation, just the JSON."
                ),
            },
            {"role": "user", "content": f"Topic: {topic}"},
        ],
    )

    raw = response.choices[0].message.content.strip()
    start, end = raw.find("{"), raw.rfind("}") + 1
    data = json.loads(raw[start:end])
    return data["subject_a"], data["subject_b"]

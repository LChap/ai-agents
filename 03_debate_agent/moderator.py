"""
Moderator: writes intro, scores argument strength by subject name, and closes the debate.
"""
import re
import sys
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL


def moderate(topic: str, subject_a: str, subject_b: str, cases: dict[str, str]) -> dict:
    """
    Evaluates both subjects and returns intro, verdict with percentages, and closing.

    Returns:
        Dict with keys: text, a_pct, b_pct
    """
    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=800,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an impartial debate moderator. Evaluate both sides based on the "
                    "strength, evidence, and logic of their arguments. Assign a percentage score "
                    "to each subject reflecting how compelling their case is (must add to 100%). "
                    "Be honest and analytical. Use markdown."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Topic: {topic}\n\n"
                    f"--- CASE FOR {subject_a.upper()} ---\n{cases[subject_a]}\n\n"
                    f"--- CASE FOR {subject_b.upper()} ---\n{cases[subject_b]}\n\n"
                    "Write the following sections:\n"
                    "## Introduction\n"
                    "(Brief framing of the debate topic)\n\n"
                    "## Verdict\n"
                    f"Start with a line in this exact format:\n"
                    f"**Strength of arguments: {subject_a} X% | {subject_b} Y%**\n"
                    "Then explain what drove the scores.\n\n"
                    "## Closing Thoughts\n"
                    "(A balanced takeaway for the reader)"
                ),
            },
        ],
    )

    text = response.choices[0].message.content.strip()

    # Extract percentages — match the two numbers after the subject names
    pattern = rf"{re.escape(subject_a)}\s+(\d+)%\s*\|\s*{re.escape(subject_b)}\s+(\d+)%"
    match = re.search(pattern, text, re.IGNORECASE)
    a_pct = int(match.group(1)) if match else 50
    b_pct = int(match.group(2)) if match else 50

    return {"text": text, "a_pct": a_pct, "b_pct": b_pct}

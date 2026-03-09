"""
Generates the full news briefing using Groq.
"""
import sys
sys.path.append("..")
from shared.clients import get_groq_client, GROQ_MODEL

TONE_INSTRUCTIONS = {
    "casual":       "Write like a knowledgeable friend catching someone up over coffee. Conversational, warm, and engaging.",
    "professional": "Write in a formal, concise briefing style suitable for executives.",
    "bullet":       "Use bullet points only. No prose. Just the key facts for each story.",
}


def generate_briefing(
    name: str,
    date: str,
    topics_articles: dict[str, list[dict]],
    tone: str,
    top_story: bool,
) -> str:
    """
    Generates a full markdown briefing from the fetched articles.
    """
    tone_instruction = TONE_INSTRUCTIONS.get(tone, TONE_INSTRUCTIONS["casual"])

    # Build the source material for the prompt
    source_text = ""
    for topic, articles in topics_articles.items():
        source_text += f"\n### {topic}\n"
        for a in articles:
            source_text += f"- {a['title']}\n  {a['content'][:300]}\n  URL: {a['url']}\n"

    top_story_instruction = (
        "Start with a '## Top Story' section highlighting the single most interesting or important "
        "story across all topics before the per-topic sections. Then continue with the topics."
        if top_story
        else "Do not include a top story section."
    )

    topic_list = "\n".join(f"## {t}" for t in topics_articles.keys())

    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=1500,
        messages=[
            {
                "role": "system",
                "content": (
                    f"You are a personal news assistant writing a daily briefing. {tone_instruction} "
                    "Use markdown formatting. Keep each topic section focused and scannable."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Write a daily news briefing for {name} dated {date}.\n\n"
                    f"{top_story_instruction}\n\n"
                    f"Then write one section per topic using these headers:\n{topic_list}\n\n"
                    f"For each topic, summarize the key stories in 2-4 sentences each and include "
                    f"the source URL as a markdown link.\n\n"
                    f"Here are today's articles:\n{source_text}"
                ),
            },
        ],
    )

    return response.choices[0].message.content.strip()

"""
News Briefing Agent — orchestrator.
"""
import json
import os
from datetime import datetime
from search import fetch_news
from briefing import generate_briefing

DIVIDER = "-" * 50


def load_config(path: str = "config.json") -> dict:
    with open(path, "r") as f:
        return json.load(f)


def save_briefing(date: str, content: str):
    os.makedirs("briefings", exist_ok=True)
    filename = f"briefing_{date.replace(' ', '_').replace(',', '')}.md"
    path = os.path.join("briefings", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def run(config_path: str = "config.json") -> str:
    config = load_config(config_path)
    name = config["name"]
    topics = config["topics"]
    depth = config.get("depth", "quick")
    tone = config.get("tone", "casual")
    top_story = config.get("top_story", True)
    date = datetime.now().strftime("%B %d, %Y")

    print(f"\n{DIVIDER}")
    print(f"  News Briefing Agent")
    print(f"  For    : {name}")
    print(f"  Date   : {date}")
    print(f"  Topics : {', '.join(topics)}")
    print(DIVIDER)

    print("\n[1/2] Fetching today's news...")
    topics_articles = fetch_news(topics, depth)
    for topic, articles in topics_articles.items():
        print(f"       {topic}: {len(articles)} articles")

    print("\n[2/2] Writing your briefing...")
    briefing = generate_briefing(name, date, topics_articles, tone, top_story)

    header = f"# Daily Briefing — {date}\n\n"
    full_report = header + briefing

    path = save_briefing(date, full_report)
    print(f"\n{DIVIDER}")

    return full_report, path

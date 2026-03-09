"""
Debate Agent — orchestrator.
"""
import os
from normalize import extract_subjects
from search import fetch_arguments
from debater import build_cases_parallel
from moderator import moderate

DIVIDER = "-" * 50


def build_strength_bar(subject_a: str, subject_b: str, a_pct: int, b_pct: int, width: int = 40) -> str:
    """Renders a simple ASCII strength bar for terminal output."""
    a_blocks = round((a_pct / 100) * width)
    b_blocks = width - a_blocks
    bar = f"[{'#' * a_blocks}{'-' * b_blocks}]"
    return f"{subject_a} {a_pct}%  {bar}  {b_pct}% {subject_b}"


def save_report(topic: str, content: str) -> str:
    os.makedirs("debates", exist_ok=True)
    filename = topic[:50].strip().replace(" ", "_").replace("?", "").replace("/", "-") + ".md"
    path = os.path.join("debates", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def run(topic: str, depth: str = "standard") -> tuple[str, str]:
    print(f"\n{DIVIDER}")
    print(f"  Debate Agent")
    print(f"  Topic : {topic}")
    print(f"  Depth : {depth}")
    print(DIVIDER)

    # Step 1: Normalize topic into two neutral subjects
    print("\n[1/4] Identifying subjects...")
    subject_a, subject_b = extract_subjects(topic)
    print(f"       Subject A : {subject_a}")
    print(f"       Subject B : {subject_b}")

    # Step 2: Research each subject independently
    print("\n[2/4] Researching each subject...")
    articles = fetch_arguments(subject_a, subject_b, depth)
    print(f"       {subject_a}: {len(articles[subject_a])} sources")
    print(f"       {subject_b}: {len(articles[subject_b])} sources")

    # Step 3: Build cases in parallel
    print("\n[3/4] Building cases (parallel)...")
    cases = build_cases_parallel(topic, subject_a, subject_b, articles)
    print(f"       {subject_a} case complete")
    print(f"       {subject_b} case complete")

    # Step 4: Moderate and score
    print("\n[4/4] Moderator scoring argument strength...")
    verdict = moderate(topic, subject_a, subject_b, cases)
    print(f"\n       {build_strength_bar(subject_a, subject_b, verdict['a_pct'], verdict['b_pct'])}")

    # Assemble full report
    report = (
        f"# Debate: {topic}\n\n"
        f"{verdict['text']}\n\n"
        f"---\n\n"
        f"## The Case for {subject_a}\n\n{cases[subject_a]}\n\n"
        f"---\n\n"
        f"## The Case for {subject_b}\n\n{cases[subject_b]}\n\n"
    )

    path = save_report(topic, report)
    print(f"\n{DIVIDER}")

    return report, path

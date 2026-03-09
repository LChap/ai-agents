"""
Research Summarizer Agent — main orchestrator.
"""
from search import generate_queries, search_web
from scraper import fetch_page
from summarizer import summarize_source
from synthesizer import synthesize
from credibility import score_source

VALID_DEPTHS = ("quick", "standard", "deep")

DIVIDER = "-" * 50


def run(topic: str, depth: str = "standard") -> str:
    """
    Run the full research pipeline.

    Args:
        topic: The research topic or question.
        depth: "quick" (~4 sources), "standard" (~7), or "deep" (~12)

    Returns:
        A markdown-formatted research report.
    """
    if depth not in VALID_DEPTHS:
        raise ValueError(f"depth must be one of {VALID_DEPTHS}")

    print(f"\n{DIVIDER}")
    print(f"  Research Summarizer Agent")
    print(f"  Topic : {topic}")
    print(f"  Depth : {depth}")
    print(DIVIDER)

    # Step 1: Generate search queries
    print("\n[1/4] Generating search queries...")
    queries = generate_queries(topic, depth)
    for q in queries:
        print(f"       > {q}")

    # Step 2: Search the web
    print("\n[2/4] Searching the web...")
    results = search_web(queries, depth)
    print(f"       Found {len(results)} sources")

    # Step 3: Score credibility, scrape, summarize each source
    print("\n[3/4] Reading and summarizing sources...")
    sources = []
    for r in results:
        credibility = score_source(r["url"])
        text = fetch_page(r["url"], fallback_snippet=r["content"])
        summary = summarize_source(r["title"], r["url"], text, topic)
        sources.append({
            "title": r["title"],
            "url": r["url"],
            "summary": summary,
            "credibility": credibility,
        })
        print(f"       {credibility['emoji']:8} {r['title'][:55]}")

    # Step 4: Synthesize final report
    print("\n[4/4] Synthesizing final report...")
    report = synthesize(topic, sources)

    print(f"\n{DIVIDER}")
    return report

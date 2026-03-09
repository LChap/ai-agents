"""
CLI entry point for the Research Summarizer Agent.

Usage:
    python run.py --topic "history of the Roman Empire" --depth quick
    python run.py --topic "latest advances in fusion energy" --depth deep
    python run.py --topic "how does CRISPR work"           # defaults to standard
"""
import argparse
import sys
import os

# Save report to file
def save_report(topic: str, report: str):
    filename = topic[:40].strip().replace(" ", "_").replace("/", "-") + ".md"
    os.makedirs("reports", exist_ok=True)
    path = os.path.join("reports", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# Research Report: {topic}\n\n")
        f.write(report)
    return path


def main():
    parser = argparse.ArgumentParser(description="Research Summarizer Agent")
    parser.add_argument("--topic", required=True, help="Research topic or question")
    parser.add_argument(
        "--depth",
        choices=["quick", "standard", "deep"],
        default="standard",
        help="Search depth (default: standard)",
    )
    parser.add_argument("--no-save", action="store_true", help="Skip saving report to reports/ folder")
    args = parser.parse_args()

    from agent import run
    report = run(args.topic, args.depth)

    print("\n" + "=" * 60)
    print(report)

    if not args.no_save:
        path = save_report(args.topic, report)
        print(f"\n[Saved] {path}")


if __name__ == "__main__":
    main()

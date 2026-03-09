"""
CLI entry point for the Debate Agent.

Usage:
    python run.py --topic "social media does more harm than good"
    python run.py --topic "AI will replace software engineers" --depth deep
"""
import argparse
from agent import run


def main():
    parser = argparse.ArgumentParser(description="Debate Agent")
    parser.add_argument("--topic", required=True, help="The debate topic or question")
    parser.add_argument(
        "--depth",
        choices=["quick", "standard", "deep"],
        default="standard",
        help="Research depth (default: standard)",
    )
    args = parser.parse_args()

    report, path = run(args.topic, args.depth)

    print("\n" + "=" * 60)
    print(report)
    print(f"\n[Saved] {path}")


if __name__ == "__main__":
    main()

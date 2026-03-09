"""
CLI entry point for the News Briefing Agent.

Usage:
    python run.py
    python run.py --config config.json
"""
import argparse
from agent import run


def main():
    parser = argparse.ArgumentParser(description="News Briefing Agent")
    parser.add_argument(
        "--config",
        default="config.json",
        help="Path to config file (default: config.json)",
    )
    args = parser.parse_args()

    report, path = run(args.config)

    print("\n" + "=" * 60)
    print(report)
    print(f"\n[Saved] {path}")


if __name__ == "__main__":
    main()

"""
Run this first to verify your API keys are working.
Usage: python 00_setup/test_clients.py
"""
import sys
sys.path.append("..")
from shared.clients import get_anthropic_client, get_groq_client, CLAUDE_HAIKU, GROQ_MODEL


def test_anthropic():
    print("Testing Anthropic (Claude)...")
    client = get_anthropic_client()
    response = client.messages.create(
        model=CLAUDE_HAIKU,
        max_tokens=50,
        messages=[{"role": "user", "content": "Say 'Anthropic OK' and nothing else."}]
    )
    print(f"  {response.content[0].text}")


def test_groq():
    print("Testing Groq...")
    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        max_tokens=50,
        messages=[{"role": "user", "content": "Say 'Groq OK' and nothing else."}]
    )
    print(f"  {response.choices[0].message.content}")


if __name__ == "__main__":
    test_anthropic()
    test_groq()
    print("\nAll clients working!")

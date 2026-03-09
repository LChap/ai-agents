"""
Shared API client setup for all agents.
Supports Anthropic (Claude) and Groq.
"""
import os
from dotenv import load_dotenv

load_dotenv()


def get_anthropic_client():
    """Returns an Anthropic client using ANTHROPIC_API_KEY from .env"""
    from anthropic import Anthropic
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set in .env")
    return Anthropic(api_key=api_key)


def get_groq_client():
    """Returns a Groq client using GROQ_API_KEY from .env"""
    from groq import Groq
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not set in .env")
    return Groq(api_key=api_key)


# Model constants
CLAUDE_MODEL = "claude-sonnet-4-6"         # Best for complex reasoning
CLAUDE_HAIKU = "claude-haiku-4-5-20251001" # Faster/cheaper Claude option
GROQ_MODEL = "llama-3.3-70b-versatile"     # Free, fast, capable

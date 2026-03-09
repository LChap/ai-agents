# AI Agent Portfolio

A collection of AI agents built with Python using the Anthropic (Claude) and Groq APIs.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and add your API keys:
   ```bash
   cp .env.example .env
   ```

3. Verify everything works:
   ```bash
   python 00_setup/test_clients.py
   ```

## Agents

| # | Agent | Model | Description |
|---|-------|-------|-------------|
| — | More coming soon | — | — |

## Structure

```
ai-agents/
├── shared/          # Shared API clients and utilities
├── 00_setup/        # Setup and connection tests
└── 0N_agent_name/   # Each agent is self-contained
```

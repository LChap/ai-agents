# Research Summarizer Agent

Searches the web and produces a structured research report on any topic.

## How it works

```
User Input → [Groq] Generate queries → [Tavily] Search web
          → [Groq] Summarize each source → [Groq] Synthesize report
```

Entirely free — Groq handles all LLM calls, Tavily handles search.

## Usage

```bash
# Quick overview (~4 sources)
python run.py --topic "quantum computing" --depth quick

# Standard research (~7 sources)
python run.py --topic "latest advances in fusion energy"

# Deep dive (~12 sources)
python run.py --topic "history of the Roman Empire" --depth deep

# Save report to file
python run.py --topic "CRISPR gene editing" --depth standard --save
```

## Required API Keys (in ../.env)

```
GROQ_API_KEY=...
TAVILY_API_KEY=...
```

# News Briefing Agent

Fetches today's news across your chosen topics and writes a personalized daily briefing.

## How it works

```
config.json (your topics) -> [Tavily] Fetch news -> [Groq] Write briefing -> Saved markdown
```

## Usage

```bash
python run.py
```

That's it. Edit `config.json` to change your topics, tone, or depth.

## Config options

```json
{
    "name": "Your Name",
    "topics": ["Agentic AI design", "emerging technology", "stock market standouts"],
    "depth": "quick",
    "tone": "casual",
    "top_story": true
}
```

| Option | Values |
|---|---|
| `depth` | `quick`, `standard`, `deep` |
| `tone` | `casual`, `professional`, `bullet` |
| `top_story` | `true` / `false` |

## Required API Keys (in ../.env)

```
GROQ_API_KEY=...
TAVILY_API_KEY=...
```

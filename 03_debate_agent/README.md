# Debate Agent

Takes any topic, researches both sides, and delivers a structured debate with an argument strength score.

## How it works

```
Topic -> [Tavily] Research both sides
      -> [Groq] Build FOR case  |  [Groq] Build AGAINST case  (parallel)
      -> [Groq] Moderator scores argument strength (X% vs Y%)
      -> Saved markdown report
```

FOR and AGAINST cases are generated simultaneously, making this faster than running sequentially.

## Usage

```bash
python run.py --topic "social media does more harm than good"
python run.py --topic "AI will replace software engineers" --depth deep
python run.py --topic "universal basic income would help society" --depth quick
```

## Output

Each debate report includes:
- **Introduction** — framing of the topic
- **Verdict** — argument strength score (e.g. FOR 65% | AGAINST 35%)
- **Closing Thoughts** — balanced takeaway
- **The Case For** — full sourced argument
- **The Case Against** — full sourced argument

## Required API Keys (in ../.env)

```
GROQ_API_KEY=...
TAVILY_API_KEY=...
```

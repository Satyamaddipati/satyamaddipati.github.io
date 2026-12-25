<!--
  README template for project repos. Replace every <angle-bracket> placeholder and delete
  sections that don't apply rather than leaving them empty. Keep the order: a recruiter
  reads the first screen (summary, diagram, results) and maybe the "My role" line.

  Rules this template assumes:
  - Every number in Results has a baseline and says how it was measured.
  - "My role" says plainly what you built and what teammates built.
  - "Run" is one command that works on a clean clone.
-->

# <Project name>

<One sentence: what it does, for whom, with the core stack.> <One sentence: the headline result and its baseline.>

**My role:** <What you personally built.> <Team size, and what others built, e.g. "Team of two: my co-author built the training pipeline.">

[Write-up](<portfolio URL>) · [Demo](<demo URL>) · [Report](<report URL>)

## Architecture

```mermaid
flowchart LR
    client[Client] -->|HTTP / WebSocket| api[API service<br/>FastAPI]
    api --> cache[(Cache<br/>Redis)]
    api --> db[(Database<br/>PostgreSQL)]
    api --> retriever[Retriever]
    retriever --> index[(Vector index)]
    api --> llm[LLM<br/>hosted or self-served]
```

<!-- Replace the nodes above with your real components. Keep it to the request path: 5–9 boxes. -->

<Two or three sentences walking the request path: what happens from request to response, and where state lives.>

## Results

| Metric | This project | Baseline | How measured |
| --- | --- | --- | --- |
| <e.g. p95 latency> | <value> | <value and what the baseline is> | <load, hardware, sample size> |
| <e.g. accuracy / hit rate> | <value> | <value> | <dataset, split, n> |
| <e.g. cost per 1K requests> | <value> | <value> | <pricing date, model> |

<One sentence on what the numbers do NOT show, e.g. sample size or single run.>

## Run it

```bash
<one command, e.g. docker compose up --build   or   make run>
```

Then open <URL> or try:

```bash
<one example request, e.g. curl -s localhost:8000/ask -d '{"q": "..."}'>
```

Requirements: <runtime versions, GPU if any, API keys as env vars named in .env.example>.

## Tests

```bash
<one command, e.g. pytest -q   or   make test>
```

<What the tests cover: unit, integration against a real service, evaluation harness. Note anything that needs a GPU or network.>

## Design decisions

- **<Decision>:** <What you chose, the alternative you rejected, and why.>
- **<Decision>:** <...>
- **<Decision>:** <...>

## Limitations

- <What breaks or wasn't tested: scale, edge cases, data coverage.>
- <What you would do next with more time.>

## Repository layout

```
<top-level folders, one line each>
```

## License

<License, or "All rights reserved" for code shared for review only.>

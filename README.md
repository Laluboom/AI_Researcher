# AI_Researcher

## New direction

`AI_Researcher` is no longer just a scraper prototype. The target shape for this project is a research execution system that combines:

- strong prompting;
- a clear agent and sub-agent workflow;
- MCP-style tool access;
- disciplined evidence handling;
- report generation that stays grounded in sources.

The goal is simple: take a task or research brief, collect evidence with the right tools, route work across specialized agents, and produce accurate, high-signal research reports instead of shallow summaries.

## Current foundation

The current local codebase already gives a starting point:

- `ai_researcher/main.py`
  Current Streamlit entry point.
- `ai_researcher/scraper.py`
  Selenium-based page fetch plus body extraction helpers.
- `ai_researcher/AI_parser.py`
  Local Ollama extraction pass over scraped content.
- `ai_researcher/url_lister.py`
  Incomplete search-helper draft that should either become a real discovery module or be removed.

Observed limits in the current prototype:

- the current Streamlit flow is still a prototype;
- the local Selenium fetcher should become a fallback tool, not the whole research system;
- `chromedriver.exe` is local-only and ignored; prefer a system ChromeDriver or `CHROMEDRIVER_PATH`;
- the project has almost no tests;
- the old flow focuses on one scraped page, not a multi-source research process.

## Target system

The project should evolve into a small research stack with five layers.

### 1. Intake and task framing

Input:

- research question;
- output format;
- constraints;
- time horizon;
- required evidence standard.

Output:

- a normalized brief;
- acceptance criteria for the final answer;
- a research plan with explicit sub-questions.

### 2. Tooling and evidence collection

This layer should use MCP-accessible or adapter-wrapped tools for:

- web search;
- page fetch and readability extraction;
- source classification;
- note capture;
- citation formatting;
- optional local scraping for hard pages.

The current Selenium scraper can stay as one fallback tool, not the whole system.

### 3. Agent and sub-agent structure

Recommended structure:

- `Lead Research Agent`
  Owns the brief, plan, quality bar, and final report.
- `Discovery Agent`
  Finds candidate sources and removes junk.
- `Extraction Agent`
  Pulls claims, quotes, metrics, dates, and entities from selected sources.
- `Verification Agent`
  Cross-checks important claims across multiple sources and flags uncertainty.
- `Report Agent`
  Turns verified notes into a concise, cited report.

Sub-agent rules:

- each sub-agent gets one bounded responsibility;
- each sub-agent returns structured output, not free-form rambling;
- no agent may invent citations;
- the lead agent decides when evidence is sufficient;
- unresolved conflicts must be surfaced explicitly in the report.

### 4. Prompting standard

Prompts in this repo should be built around the following pattern:

1. role;
2. task;
3. allowed tools;
4. evidence rules;
5. output schema;
6. failure behavior.

Core prompting requirements:

- ask for extraction before synthesis when accuracy matters;
- force the model to separate facts, inference, and unknowns;
- require citations or source IDs for every material claim;
- forbid filling gaps with plausible guesses;
- define what to do when evidence conflicts or is incomplete.

### 5. Report generation

Every research output should aim to include:

- executive answer;
- key findings;
- evidence table or citation list;
- contradictions or open questions;
- confidence level;
- next actions if the task is incomplete.

## Prompt design blueprint

Use this shape for the main orchestration prompt:

```text
You are the Lead Research Agent.

Goal:
Produce an accurate research report for the given brief.

Rules:
- Prefer tool evidence over memory.
- Do not state a claim unless it is supported by a cited source.
- Mark each output item as Fact, Inference, or Open Question.
- If evidence conflicts, show the conflict instead of resolving it by guesswork.
- Use sub-agents only for bounded tasks with explicit outputs.

Deliverable:
- Short answer
- Findings
- Citations
- Risks / unknowns
- Recommended next step
```

Use this shape for extraction prompts:

```text
Extract only the information relevant to the query.

Return:
- source_id
- claim
- supporting quote or paraphrase
- date if present
- confidence

If the source does not answer the query, return an empty result.
```

## MCP tool direction

This repo should move toward a tool contract rather than hard-coded one-off logic.

Recommended MCP categories:

- `search`
  Search the web or a local index for candidate sources.
- `fetch`
  Retrieve full source content.
- `extract`
  Clean HTML, isolate article text, and split into chunks.
- `verify`
  Compare claims across sources.
- `store`
  Save notes, evidence, and report artifacts.
- `report`
  Render markdown or JSON output for final delivery.

In practice, the current code can be refactored into adapters:

- `scrape_page` becomes a `fetch` fallback;
- `html_extractor` and `body_formatter` become `extract` helpers;
- `parse_with_ollama` becomes an extraction stage, not the final answering system.

## Suggested repo evolution

Short-term:

- stabilize the current scraper and parser code;
- document setup and local run flow;
- add tests for extraction helpers;
- keep local drivers, logs, and generated outputs out of Git.

Mid-term:

- separate orchestration, tools, prompts, and report schemas;
- define structured outputs for each agent;
- add multi-source collection and verification;
- replace ad hoc prompting with prompt templates and task-specific contracts.

Long-term:

- add an MCP-facing tool layer;
- support sub-agent delegation cleanly;
- store evidence and report outputs in a reusable format;
- benchmark report accuracy on repeatable research tasks.

## What success looks like

The project should eventually be able to do this reliably:

1. accept a research brief;
2. decompose it into sub-questions;
3. gather evidence from multiple tools or sources;
4. verify the highest-risk claims;
5. produce a structured report with citations and uncertainty clearly marked.

If a task cannot be answered confidently, the system should say that directly and explain what evidence is missing.

# Cron brief — AI_Researcher

Run time: 2026-05-28 10:00 Europe/London

## Brief
`AI_Researcher` is a local Python prototype for page-focused extraction. The current observed path is Streamlit UI -> Selenium page fetch -> BeautifulSoup body extraction -> Ollama-backed targeted extraction over text chunks.

## Purpose
Provide targeted extraction from a single scraped page while the repository’s `README.md` frames a larger future research-agent system.

## Stack
- Python / Poetry
- Streamlit
- Selenium
- BeautifulSoup
- LangChain + Ollama

## Likely entry points
- `ai_researcher/main.py`
- `ai_researcher/scraper.py`
- `ai_researcher/AI_parser.py`

## Current state
- The present implementation is still the single-page scrape/extract prototype in `ai_researcher/main.py`.
- `README.md` mostly documents target architecture and repo direction, not a grounded current operating guide.
- `tests/` contains only `__init__.py`, so test coverage is effectively absent from directly observed files.
- `url_lister.py` is present but incomplete.

## Gaps / risks
- `AI_parser.py` likely passes the chunk index into the model instead of the chunk text.
- `main.py` relies on top-level imports that may break depending on launch location.
- `url_lister.py` references Selenium symbols that are not defined in that file.
- The checked-in `chromedriver.exe` is Windows-specific.
- Non-Windows runtime expectations are insufficient evidence from inspected files.

## Next TODOs
1. Fix `parse_with_ollama()` so it iterates as `(index, chunk)` and sends actual chunk text to `chain.invoke()`.
2. Replace fragile imports in `ai_researcher/main.py` with package-safe imports and document the exact launch command that matches them.
3. Add a real test module for `html_extractor()`, `body_formatter()`, and `split_text()`, then either complete or remove `url_lister.py` based on the intended architecture.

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
- The old incomplete `url_lister.py` draft was removed during repo standardization.

## Gaps / risks
- The Streamlit flow is still a prototype and has no automated coverage.
- Ollama and the configured local model are assumed to be available.
- Local ChromeDriver binaries are ignored; use a system driver or `CHROMEDRIVER_PATH`.
- Selenium/Chrome availability is assumed and should be checked at startup.

## Next TODOs
1. Add startup checks for ChromeDriver, Chrome/Chromium, Ollama, and the configured Ollama model.
2. Add tests for `html_extractor()`, `body_formatter()`, `split_text()`, and parser chunk handling with mocked Ollama calls.
3. Decide whether the Selenium fetcher remains the primary collection path or becomes a fallback behind a broader research-source layer.

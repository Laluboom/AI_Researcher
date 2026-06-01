AI_Researcher was the oldest eligible project selected on 2026-06-01.

Changes made this run:
- Added `ai_researcher/dependency_checks.py` to verify ChromeDriver, Chrome/Chromium, Ollama CLI, and the configured Ollama model before runtime.
- Updated `ai_researcher/main.py` to show those checks in Streamlit and disable `Scrape` or `Elaborate Text` when prerequisites are missing.
- Updated `ai_researcher/AI_parser.py` to resolve the Ollama model lazily from `OLLAMA_MODEL` instead of hard-coding it at import time.

What was verified:
- `python3 -m py_compile ai_researcher/*.py` passed.
- Direct dependency probe confirmed `ollama` is installed, but `llama3.2:1b` is not installed.
- No `chromedriver` or Chrome/Chromium browser binary was detected on this machine.
- `git pull --ff-only` failed because the configured SSH remote could not be reached due to local SSH config permission errors.

Current follow-up:
- Install the Python dependencies from `pyproject.toml`, then launch the Streamlit app to verify the UI end-to-end.
- Add tests for `scraper.py` helpers and the parser chunk loop.

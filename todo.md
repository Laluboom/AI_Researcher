# TODOs

1. [done] **Add startup dependency checks** — completed in `ai_researcher/dependency_checks.py:1-105`, `ai_researcher/main.py:20-58`, and `ai_researcher/AI_parser.py:24-32`.

2. **Set up a local environment and smoke-test the app** — install the dependencies declared in `pyproject.toml:1-18`, then launch `ai_researcher/main.py:17-63` through Streamlit to confirm the new dependency panel and button gating behave correctly with real packages installed.

3. **Add tests for extraction helpers** — cover `html_extractor()`, `body_formatter()`, and `split_text()` in `ai_researcher/scraper.py:26-44`, plus the parser chunk loop in `ai_researcher/AI_parser.py:30-38` with mocked Ollama responses.

4. [done] **Handle scrape failures before HTML parsing** — completed in `ai_researcher/main.py:43-55` by stopping the Streamlit flow when `scrape_page()` returns no HTML or `html_extractor()` finds no `<body>`, so Selenium/navigation failures do not cascade into secondary errors.

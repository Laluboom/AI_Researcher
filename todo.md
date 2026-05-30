# TODOs

1. **Add startup dependency checks** — verify ChromeDriver, Chrome/Chromium, Ollama, and the configured Ollama model before the Streamlit workflow starts.

2. **Set up a local environment** — install dependencies from `pyproject.toml` with Poetry, or create `.venv` locally. Keep `.venv`, logs, drivers, and generated data ignored.

3. **Add tests for extraction helpers** — cover `html_extractor()`, `body_formatter()`, `split_text()`, and the parser chunk loop with mocked Ollama calls.

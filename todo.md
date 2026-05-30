# TODOs

1. **Fix the `enumerate` bug in `AI_parser.py:27`** — change `for chunk, i in enumerate(text_chunk, start=1)` to `for i, chunk in enumerate(text_chunk, start=1)` so `chain.invoke()` receives actual chunk text instead of the integer index.

2. **Set up a `.venv`** — no virtual environment exists in the project. Create one and install dependencies from `pyproject.toml`: `python3 -m venv .venv && source .venv/bin/activate && pip install streamlit selenium langchain langchain-ollama beautifulsoup4 lxml html5lib python-dotenv`.

3. **Fix bare imports, ChromeDriver path, and `url_lister.py`** — in `main.py:2–4` replace bare imports with package-relative imports so the app runs from the project root; in `scraper.py` replace the hardcoded `"../chromedriver.exe"` with a system path or env-var; either add missing Selenium imports and a driver init to `url_lister.py` or delete it (it duplicates `scrape_page()` from `scraper.py` and is currently broken).

# Reference — AI_Researcher

_Last refreshed: 2026-05-29_

## Purpose
Local research automation prototype — Streamlit UI accepts a URL, Selenium fetches the page, BeautifulSoup extracts visible body text, and an Ollama-backed LangChain prompt extracts targeted information from text chunks. Long-term direction: multi-agent MCP-style research pipeline.

## Stack
- Python 3.13+ (`pyproject.toml` defines dependencies)
- Streamlit (UI)
- Selenium + ChromeDriver (page fetching)
- BeautifulSoup4 + lxml + html5lib (HTML parsing)
- LangChain + langchain-ollama (LLM extraction, model: `llama3.2:1b`)
- python-dotenv

## Entry Point
```bash
# From ai_researcher/ directory (bare imports require this until fixed)
source ../.venv/bin/activate
streamlit run main.py
```

## Key Files
| File | Role |
|------|------|
| `ai_researcher/main.py` | Streamlit app — URL input, scrape, elaborate text flow |
| `ai_researcher/scraper.py` | `scrape_page()`, `html_extractor()`, `body_formatter()`, `split_text()` |
| `ai_researcher/AI_parser.py` | `parse_with_ollama()` — LangChain + Ollama extraction loop |
| `ai_researcher/url_lister.py` | Incomplete draft — `top_5_links`, `search_google`, `scrape_page` stub with missing imports |
| `pyproject.toml` | Poetry dependency manifest |
| `chromedriver.exe` | Windows-only ChromeDriver binary checked into repo |

## Known Bugs (confirmed by code inspection)
1. **`AI_parser.py:27`** — `for chunk, i in enumerate(text_chunk, start=1)` is unpacked backwards: `chunk` receives the integer index, `i` receives the text. `chain.invoke({"dom_content": chunk, ...})` sends an int to Ollama.
2. **`main.py:2–4`** — bare `from scraper import ...` and `from AI_parser import ...` only resolve when CWD is `ai_researcher/`. Running via `streamlit run ai_researcher/main.py` from the project root raises `ModuleNotFoundError`.
3. **`scraper.py:33`** — `Service.stop()` is called on the class (not an instance) after `driver.quit()` already ran in the `finally` block. Dead and broken.
4. **`url_lister.py`** — uses `webdriver`, `Service`, `By`, `WebDriverWait`, `EC`, and `driver` without any imports or initialization. Will `NameError` immediately.

## Run Status (2026-05-29)
Cannot run — no `.venv` present, required packages not in system Python. Syntax check passed on all source files.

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
poetry install
poetry run streamlit run ai_researcher/main.py
```

## Key Files
| File | Role |
|------|------|
| `ai_researcher/main.py` | Streamlit app — URL input, scrape, elaborate text flow |
| `ai_researcher/scraper.py` | `scrape_page()`, `html_extractor()`, `body_formatter()`, `split_text()` |
| `ai_researcher/AI_parser.py` | `parse_with_ollama()` — LangChain + Ollama extraction loop |
| `pyproject.toml` | Poetry dependency manifest |
| `chromedriver.exe` | Optional local ChromeDriver binary — ignored by Git |

## Known Bugs (confirmed by code inspection)
1. The current Streamlit prototype has no automated tests.
2. The Selenium fetcher is still a fallback-style scraper, not a full evidence collection layer.
3. Ollama model availability is assumed locally and should be checked at startup.

## Run Status (2026-05-29)
Cannot run — no `.venv` present, required packages not in system Python. Syntax check passed on all source files.

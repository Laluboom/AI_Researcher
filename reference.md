# Reference — AI_Researcher

_Last refreshed: 2026-06-09_

## Purpose
Local research automation prototype — Streamlit UI accepts a URL, Selenium fetches the page, BeautifulSoup extracts visible body text, and an Ollama-backed LangChain prompt extracts targeted information from text chunks. Long-term direction: multi-agent MCP-style research pipeline.

## Stack
- Python 3.13+ (`pyproject.toml` defines dependencies)
- Streamlit (UI)
- Selenium + ChromeDriver (page fetching)
- BeautifulSoup4 + lxml + html5lib (HTML parsing)
- LangChain + langchain-ollama (LLM extraction, default model: `llama3.2:1b`, overridable with `OLLAMA_MODEL`)
- python-dotenv

## Entry Point
```bash
poetry install
poetry run streamlit run ai_researcher/main.py
```

## Key Files
| File | Role |
|------|------|
| `ai_researcher/main.py` | Streamlit app — now shows startup dependency checks and disables blocked actions |
| `ai_researcher/dependency_checks.py` | Local environment inspection for ChromeDriver, browser, Ollama CLI, and configured Ollama model |
| `ai_researcher/scraper.py` | `scrape_page()`, `html_extractor()`, `body_formatter()`, `split_text()` |
| `ai_researcher/AI_parser.py` | `parse_with_ollama()` — LangChain + Ollama extraction loop using the configured model name |
| `pyproject.toml` | Poetry dependency manifest |

## Confirmed State
1. Startup dependency checks are implemented in `ai_researcher/dependency_checks.py` and surfaced in the UI by `ai_researcher/main.py`.
2. On this machine, `ollama` is installed and `ollama list` works, but `llama3.2:1b` is not installed. Only `nomic-embed-text:latest` was reported.
3. No `chromedriver`, `google-chrome`, `chromium`, or `chromium-browser` binary was found via `PATH`, and neither `CHROMEDRIVER_PATH` nor `CHROME_BINARY_PATH` was set during this run.
4. `git pull --ff-only` could not refresh the repo because the configured SSH remote failed with `Bad owner or permissions on /etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf`.

## Run Status (2026-06-09)
Selected todo item completed: the Streamlit scrape flow in `ai_researcher/main.py` now stops cleanly when Selenium returns no HTML or when the fetched document has no `<body>`, avoiding secondary parsing errors after a failed scrape. Source files passed `python3 -m py_compile`, but the full app was not launched because the project dependencies are still not installed locally.

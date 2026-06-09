import logging

import streamlit as st

from ai_researcher.AI_parser import parse_with_ollama
from ai_researcher.dependency_checks import DEFAULT_OLLAMA_MODEL, get_dependency_statuses
from ai_researcher.scraper import body_formatter, html_extractor, scrape_page, split_text

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('scraper_main.log', mode='w'),
                              logging.StreamHandler()]
                    )
ScraperLogger = logging.getLogger('ScraperLogger')


ScraperLogger.info("Starting the Streamlit App")
st.title("AI Researcher")

dependency_statuses = get_dependency_statuses(DEFAULT_OLLAMA_MODEL)
missing_scrape_dependency = any(
    not status.ok for status in dependency_statuses if status.label in {"ChromeDriver", "Chrome/Chromium"}
)
missing_parser_dependency = any(
    not status.ok for status in dependency_statuses if status.label.startswith("Ollama")
)

with st.expander("Startup dependency checks", expanded=True):
    for status in dependency_statuses:
        marker = "OK" if status.ok else "MISSING"
        st.write(f"{marker} - {status.label}: {status.detail}")

if missing_scrape_dependency:
    st.warning("Scrape is disabled until Chrome/Chromium and ChromeDriver are available.")

if missing_parser_dependency:
    st.warning(
        f"Parsing is disabled until Ollama and the configured model ({DEFAULT_OLLAMA_MODEL}) are available."
    )

url = st.text_input("Enter the URL you wish to scrape: ")

if st.button("Scrape", disabled=missing_scrape_dependency):
    st.write(f"Scraping {url}...")
    result = scrape_page(url)
    if not result:
        st.error("Scrape failed before HTML parsing. Check the URL and local browser setup.")
        ScraperLogger.error("Scrape failed before HTML parsing")
        st.stop()

    body_data = html_extractor(result)
    if body_data is None:
        st.error("Scrape completed, but no HTML body was found to format.")
        ScraperLogger.error("HTML parsing stopped because no body element was found")
        st.stop()

    formatted_body = body_formatter(body_data)
    ScraperLogger.info("Body data found and formatted")
    st.session_state.dom_content = formatted_body
    with st.expander("View the content"):
        st.text_area("Content", formatted_body, height=300)
    st.write("Scraping complete")
    ScraperLogger.info("Scraping complete")
    
if "dom_content" in st.session_state:
    parsed_text = st.text_area("What content do you wish to view")

    if st.button("Elaborate Text", disabled=missing_parser_dependency):
        if parsed_text:
            ScraperLogger.info("Starting content elaboration")
            text_chunk = split_text(st.session_state.dom_content)
            final_result = parse_with_ollama(text_chunk,parsed_text)
            st.write(final_result)

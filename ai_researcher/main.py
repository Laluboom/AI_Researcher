import logging

import streamlit as st

from ai_researcher.AI_parser import parse_with_ollama
from ai_researcher.scraper import body_formatter, html_extractor, scrape_page, split_text

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('scraper_main.log', mode='w'),
                              logging.StreamHandler()]
                    )
ScraperLogger = logging.getLogger('ScraperLogger')


ScraperLogger.info("Starting the Streamlit App")
st.title("AI Researcher")

url = st.text_input("Enter the URL you wish to scrape: ")

if st.button("Scrape"):
    st.write(f"Scraping {url}...")
    result = scrape_page(url)
    body_data = html_extractor(result)
    formatted_body = body_formatter(body_data)
    ScraperLogger.info("Body data found and formatted")
    st.session_state.dom_content = formatted_body
    with st.expander("View the content"):
        st.text_area("Content", formatted_body, height=300)
    st.write("Scraping complete")
    ScraperLogger.info("Scraping complete")
    
if "dom_content" in st.session_state:
    parsed_text = st.text_area("What content do you wish to view")

    if st.button("Elaborate Text"):
        if parsed_text:
            ScraperLogger.info("Starting content elaboration")
            text_chunk = split_text(st.session_state.dom_content)
            final_result = parse_with_ollama(text_chunk,parsed_text)
            st.write(final_result)

import selenium.webdriver as webdriver
from selenium.webdriver.chrome.service import Service
import logging
import os
import shutil
from bs4 import BeautifulSoup

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('scraper_main.log', mode='a'),
                              logging.StreamHandler()]
                    )
ScraperLogger = logging.getLogger('ScraperLogger')

def scrape_page(url):
    ScraperLogger.info("Starting the Scaping of url")
    ScraperLogger.info("Starting the Chrome service")
    chrome_driver_path = os.getenv("CHROMEDRIVER_PATH") or shutil.which("chromedriver")
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    service = Service(chrome_driver_path) if chrome_driver_path else Service()
    driver = webdriver.Chrome(service=service, options=options)
    
    try: 
        driver.get(url)
        ScraperLogger.info(f"Page Loaded: {url}")
        html = driver.page_source
        return html
    except Exception as e:
        ScraperLogger.error(f"An error occured: {e}")
    finally:
        driver.quit()
        ScraperLogger.info("Exited the driver")
    
def html_extractor(html):
    ScraperLogger.info("Extracting the HTML")
    soup = BeautifulSoup(html, 'html.parser')
    body_data = soup.body
    if body_data is None:
        ScraperLogger.error("No body data found")
        return None
    ScraperLogger.info("Body data found")
    return body_data
    
def body_formatter(body_content):
    ScraperLogger.info("Formatting the body data")
    # soup = BeautifulSoup(body_content, 'html.parser')
    for scrpt_OR_styl in body_content(["script", "style"]):
        scrpt_OR_styl.extract()
    formatted_body = body_content.get_text(separator="\n")
    formatted_body = "\n".join(
                                line.strip() for line in formatted_body.splitlines() if line.strip())
    return formatted_body 

def split_text(text, max_length=4000):
    ScraperLogger.info("Splitting the text")
    text_chunk = [text[i:i+max_length] for i in range(0, len(text), max_length)]
    return text_chunk

import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('scraper_main.log', mode='a'),
                              logging.StreamHandler()]
                    )
ScraperLogger = logging.getLogger('ScraperLogger')

search_query = "python selenium tutorial"
url = f"https://www.google.com/search?q={search_query.replace(' ', '+')}"

def top_5_links(url):
    chrome_driver_path = "../chromedriver.exe"
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(chrome_driver_path), options=options)
    try: 
        driver.get(url)
        ScraperLogger.info(f"Page Loaded: {url}")
        html = driver.page_source
        return html
    except Exception as e:
        ScraperLogger.error(f"An error occured: {e}")
    finally:
        driver.quit()
        Service.stop()
        ScraperLogger.info("Exited the driver")
    
def scrape_page(url):
    ScraperLogger.info("Starting the Scaping of url")
    ScraperLogger.info("Starting the Chrome service")
    chrome_driver_path = "../chromedriver.exe"
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(chrome_driver_path), options=options)
    
    try: 
        driver.get(url)
        ScraperLogger.info(f"Page Loaded: {url}")
        html = driver.page_source
        return html
    except Exception as e:
        ScraperLogger.error(f"An error occured: {e}")
    finally:
        driver.quit()
        Service.stop()
        ScraperLogger.info("Exited the driver")
        

def search_google(query):
    driver.get("https://www.google.com/")
    click_button("Reject all")
    search_box = driver.find_element(By.NAME, "q")
    search_box = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.NAME, "q")))
    search_box.send_keys(query)     
    search_box.submit()
    WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.CSS_SELECTOR, "h3")))
    results = driver.find_elements(By.CSS_SELECTOR, "h3")
    links = []
    for result in results[:5]:
        parent = result.find_element(By.XPATH, "..")
        link = parent.get_attribute("href")
        if link:
            links.append(link)
    return links
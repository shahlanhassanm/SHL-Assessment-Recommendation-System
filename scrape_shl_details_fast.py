import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
import os
from concurrent.futures import ThreadPoolExecutor, as_completed

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

URLS_FILE = 'data/product_urls.csv'
CATALOG_FILE = 'data/product_catalog.csv'
MAX_WORKERS = 10

def scrape_single_url(row):
    url = row['URL']
    category = row['Category']
    name = row['Assessment Name']
    
    try:
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        if response.status_code != 200:
            logging.warning(f"Failed {url}: {response.status_code}")
            return None
            
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract Title
        title = soup.find('h1')
        title_text = title.get_text(strip=True) if title else name
        
        # Extract Description
        description = ""
        main_content = soup.find('main') or soup.find('article') or soup.find('body')
        if main_content:
            ps = main_content.find_all('p')
            valid_ps = [p.get_text(strip=True) for p in ps if len(p.get_text(strip=True)) > 50]
            description = " ".join(valid_ps[:5])
        
        return {
            'Assessment Name': title_text,
            'URL': url,
            'Description': description,
            'Category': category
        }
    except Exception as e:
        logging.error(f"Error {url}: {e}")
        return None

def scrape_details_fast():
    if not os.path.exists(URLS_FILE):
        logging.error(f"{URLS_FILE} not found.")
        return

    urls_df = pd.read_csv(URLS_FILE)
    
    # Load existing catalog
    if os.path.exists(CATALOG_FILE):
        try:
            existing_df = pd.read_csv(CATALOG_FILE)
            scraped_urls = set(existing_df['URL'].tolist())
            logging.info(f"Resuming... {len(scraped_urls)} already scraped.")
        except:
            scraped_urls = set()
            pd.DataFrame(columns=['Assessment Name', 'URL', 'Description', 'Category']).to_csv(CATALOG_FILE, index=False)
    else:
        scraped_urls = set()
        pd.DataFrame(columns=['Assessment Name', 'URL', 'Description', 'Category']).to_csv(CATALOG_FILE, index=False)

    # Filter URLs to scrape
    to_scrape = []
    for index, row in urls_df.iterrows():
        if row['URL'] not in scraped_urls:
            to_scrape.append(row)
            
    logging.info(f"Scraping {len(to_scrape)} items with {MAX_WORKERS} threads...")
    
    results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_url = {executor.submit(scrape_single_url, row): row['URL'] for row in to_scrape}
        
        completed = 0
        for future in as_completed(future_to_url):
            res = future.result()
            if res:
                results.append(res)
            
            completed += 1
            if completed % 10 == 0:
                logging.info(f"Progress: {completed}/{len(to_scrape)}")
                
                # Save intermediate results
                if results:
                    pd.DataFrame(results).to_csv(CATALOG_FILE, mode='a', header=False, index=False)
                    results = [] # Clear buffer

    # Save remaining
    if results:
        pd.DataFrame(results).to_csv(CATALOG_FILE, mode='a', header=False, index=False)
        
    logging.info("Fast scraping completed.")

if __name__ == "__main__":
    scrape_details_fast()

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

URLS_FILE = 'data/product_urls.csv'
CATALOG_FILE = 'data/product_catalog.csv'

def scrape_details():
    if not os.path.exists(URLS_FILE):
        logging.error(f"{URLS_FILE} not found. Run scrape_shl_urls.py first.")
        return

    urls_df = pd.read_csv(URLS_FILE)
    total_urls = len(urls_df)
    logging.info(f"Found {total_urls} URLs to scrape.")
    
    # Load existing catalog to resume
    if os.path.exists(CATALOG_FILE):
        try:
            existing_df = pd.read_csv(CATALOG_FILE)
            scraped_urls = set(existing_df['URL'].tolist())
            logging.info(f"Resuming... {len(scraped_urls)} already scraped.")
        except Exception as e:
            logging.warning(f"Could not read existing catalog: {e}. Starting fresh.")
            scraped_urls = set()
    else:
        scraped_urls = set()
        # Create file with header if it doesn't exist
        pd.DataFrame(columns=['Assessment Name', 'URL', 'Description', 'Category']).to_csv(CATALOG_FILE, index=False)

    for index, row in urls_df.iterrows():
        url = row['URL']
        if url in scraped_urls:
            continue
            
        logging.info(f"[{index+1}/{total_urls}] Scraping: {url}")
        
        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            if response.status_code != 200:
                logging.warning(f"Failed to fetch {url}")
                continue
                
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract Title (use the one from URL list or page)
            title = soup.find('h1')
            title_text = title.get_text(strip=True) if title else row['Assessment Name']
            
            # Extract Description
            description = ""
            main_content = soup.find('main') or soup.find('article') or soup.find('body')
            if main_content:
                # Try to find a specific description container first
                # Often in a div with class 'content' or 'description' or just paragraphs
                # We'll grab the first few paragraphs of the main content
                ps = main_content.find_all('p')
                # Filter out short texts or cookie notices
                valid_ps = [p.get_text(strip=True) for p in ps if len(p.get_text(strip=True)) > 50]
                description = " ".join(valid_ps[:5]) # First 5 paragraphs to get more context
            
            item = {
                'Assessment Name': title_text,
                'URL': url,
                'Description': description,
                'Category': row['Category']
            }
            
            # Append to CSV
            pd.DataFrame([item]).to_csv(CATALOG_FILE, mode='a', header=False, index=False)
            scraped_urls.add(url)
            
            time.sleep(0.2) # Be polite
            
        except Exception as e:
            logging.error(f"Error scraping {url}: {e}")
            
    logging.info("Scraping completed.")

if __name__ == "__main__":
    scrape_details()

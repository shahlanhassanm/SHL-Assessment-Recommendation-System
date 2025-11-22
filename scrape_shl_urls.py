import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

def scrape_urls():
    logging.info(f"Starting URL scrape of {CATALOG_URL}")
    
    product_links = []
    seen_urls = set()
    
    for type_id in range(1, 11):
        logging.info(f"Scraping Type {type_id}...")
        start = 0
        while True:
            page_url = f"{CATALOG_URL}?start={start}&type={type_id}"
            logging.info(f"Fetching list page: {page_url}")
            
            try:
                response = requests.get(page_url, headers={'User-Agent': 'Mozilla/5.0'})
                if response.status_code != 200:
                    logging.warning(f"Failed to fetch {page_url}")
                    break
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                table_cells = soup.find_all('td', class_='custom__table-heading__title')
                
                found_on_page = 0
                items_on_page_count = 0
                for cell in table_cells:
                    a_tag = cell.find('a')
                    if a_tag and a_tag.get('href'):
                        href = a_tag['href']
                        full_url = href if href.startswith('http') else BASE_URL + href
                        
                        if full_url not in seen_urls:
                            category = "Individual Test Solution" if type_id == 1 else "Pre-packaged Job Solution"
                            product_links.append({
                                'URL': full_url,
                                'Category': category,
                                'Assessment Name': a_tag.get_text(strip=True)
                            })
                            seen_urls.add(full_url)
                            found_on_page += 1
                    items_on_page_count += 1
                
                if items_on_page_count == 0:
                    logging.info(f"No more products found for Type {type_id} at start={start}. Stopping.")
                    break
                
                logging.info(f"Found {items_on_page_count} items on page ({found_on_page} new).")
                start += 12
                time.sleep(0.2)
                
            except Exception as e:
                logging.error(f"Error fetching list page {page_url}: {e}")
                break
        
    # Save to CSV
    df = pd.DataFrame(product_links)
    logging.info(f"Scraped {len(df)} product URLs total.")
    
    df.to_csv('data/product_urls.csv', index=False)
    logging.info("Saved to data/product_urls.csv")

if __name__ == "__main__":
    scrape_urls()

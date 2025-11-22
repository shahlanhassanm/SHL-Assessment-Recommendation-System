import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

BASE_URL = "https://www.shl.com"
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

def scrape_catalog():
    logging.info(f"Starting scrape of {CATALOG_URL}")
    
    assessments = []
    seen_urls = set()
    
    # The catalog seems to have two main sections, type=1 and type=2
    # Pagination uses 'start' parameter, incrementing by 12
    
    for type_id in [1, 2]:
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
                
                # Find product links in the table
                # Based on debug_page.html, links are in <td class="custom__table-heading__title"> <a href="...">
                
                product_links = []
                table_cells = soup.find_all('td', class_='custom__table-heading__title')
                
                for cell in table_cells:
                    a_tag = cell.find('a')
                    if a_tag and a_tag.get('href'):
                        href = a_tag['href']
                        full_url = href if href.startswith('http') else BASE_URL + href
                        if full_url not in seen_urls:
                            product_links.append(full_url)
                            seen_urls.add(full_url)
                
                if not product_links:
                    logging.info(f"No more products found for Type {type_id} at start={start}. Stopping.")
                    break
                
                logging.info(f"Found {len(product_links)} new products on this page.")
                
                for url in product_links:
                    try:
                        logging.info(f"Scraping product: {url}")
                        prod_response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
                        if prod_response.status_code != 200:
                            logging.warning(f"Failed to fetch {url}")
                            continue
                            
                        prod_soup = BeautifulSoup(prod_response.content, 'html.parser')
                        
                        # Extract Title
                        title = prod_soup.find('h1')
                        title_text = title.get_text(strip=True) if title else "Unknown"
                        
                        # Extract Description
                        description = ""
                        main_content = prod_soup.find('main') or prod_soup.find('article') or prod_soup.find('body')
                        if main_content:
                            # Try to find a specific description container first
                            # Often in a div with class 'content' or similar. 
                            # Let's try to grab the first substantial text block.
                            ps = main_content.find_all('p')
                            valid_ps = [p.get_text(strip=True) for p in ps if len(p.get_text(strip=True)) > 50]
                            description = " ".join(valid_ps[:3]) # First 3 paragraphs
                        
                        category = "Individual Test Solution" if type_id == 1 else "Pre-packaged Job Solution"
                        
                        assessments.append({
                            'Assessment Name': title_text,
                            'URL': url,
                            'Description': description,
                            'Category': category
                        })
                        
                        time.sleep(0.2) # Be polite
                        
                    except Exception as e:
                        logging.error(f"Error scraping product {url}: {e}")
                
                start += 12
                time.sleep(0.5)
                
            except Exception as e:
                logging.error(f"Error fetching list page {page_url}: {e}")
                break
        
    # Save to CSV
    df = pd.DataFrame(assessments)
    logging.info(f"Scraped {len(df)} assessments total.")
    
    df.to_csv('data/product_catalog.csv', index=False)
    logging.info("Saved to data/product_catalog.csv")

if __name__ == "__main__":
    scrape_catalog()

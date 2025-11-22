import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(message)s')

CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

def probe_types():
    for type_id in range(3, 11):
        page_url = f"{CATALOG_URL}?start=0&type={type_id}"
        try:
            response = requests.get(page_url, headers={'User-Agent': 'Mozilla/5.0'})
            if response.status_code == 200:
                if "No products found" in response.text or "custom__table-heading__title" not in response.text:
                    logging.info(f"Type {type_id}: No products found.")
                else:
                    logging.info(f"Type {type_id}: POTENTIAL PRODUCTS FOUND!")
            else:
                logging.warning(f"Type {type_id}: Status {response.status_code}")
        except Exception as e:
            logging.error(f"Type {type_id}: Error {e}")

if __name__ == "__main__":
    probe_types()

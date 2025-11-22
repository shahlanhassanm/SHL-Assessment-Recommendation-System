import pandas as pd

def check_url_match():
    catalog_df = pd.read_csv('data/product_catalog.csv')
    train_df = pd.read_excel('data/Gen_AI-Dataset.xlsx', sheet_name='Train-Set')
    
    catalog_urls = set(catalog_df['URL'].str.strip().str.lower())
    train_urls = set(train_df['Assessment_url'].str.strip().str.lower())
    
    # Normalize URLs (remove www.shl.com prefix to be safe, or just check direct match)
    # Let's try direct match first
    
    matches = 0
    misses = 0
    missing_urls = []
    
    for url in train_urls:
        if url in catalog_urls:
            matches += 1
        else:
            misses += 1
            missing_urls.append(url)
            
    print(f"Total Train URLs: {len(train_urls)}")
    print(f"Matches in Catalog: {matches}")
    print(f"Misses: {misses}")
    
    if misses > 0:
        print("\nExample Missing URLs:")
        for url in missing_urls[:5]:
            print(url)
            
    # Check if normalization helps
    # Some URLs in train might be /solutions/products... vs /products...
    print("\n--- Normalization Check ---")
    def normalize(url):
        return url.replace('https://www.shl.com', '').replace('/solutions', '')
        
    catalog_norm = set(catalog_df['URL'].apply(normalize).str.strip().str.lower())
    train_norm = set(train_df['Assessment_url'].apply(normalize).str.strip().str.lower())
    
    norm_matches = 0
    for url in train_norm:
        if url in catalog_norm:
            norm_matches += 1
            
    print(f"Matches after normalization: {norm_matches}")

if __name__ == "__main__":
    check_url_match()

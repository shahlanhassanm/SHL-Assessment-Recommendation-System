import pandas as pd
from recommendation_engine import RecommendationEngine
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(message)s')

def normalize_url(url):
    if not isinstance(url, str):
        return ""
    # Remove protocol and domain
    url = url.replace('https://www.shl.com', '').replace('http://www.shl.com', '')
    # Remove common prefixes
    url = url.replace('/solutions/products/product-catalog', '/products/product-catalog')
    # Remove view/ if present or ensure it is present? 
    # The catalog has /view/, train set has /view/
    # Let's just strip everything before /view/
    if '/view/' in url:
        url = '/view/' + url.split('/view/')[1]
    
    # Remove trailing slash
    url = url.rstrip('/')
    return url.lower()

def get_slug(url):
    if not isinstance(url, str):
        return ""
    # Extract the last part of the URL
    parts = url.rstrip('/').split('/')
    return parts[-1].lower() if parts else ""

def evaluate():
    print("Loading data...")
    try:
        train_df = pd.read_excel('data/Gen_AI-Dataset.xlsx', sheet_name='Train-Set')
    except Exception as e:
        print(f"Error loading train set: {e}")
        return

    engine = RecommendationEngine()
    if engine.df is None or engine.df.empty:
        print("Catalog is empty. Run scraper first.")
        return

    # Pre-calculate normalized URLs for catalog
    engine.df['normalized_url'] = engine.df['URL'].apply(normalize_url)
    
    k = 10
    hits = 0
    total = len(train_df)
    
    print(f"Evaluating on {total} queries...")
    
    for index, row in train_df.iterrows():
        query = row['Query']
        target_url = row['Assessment_url']
        target_norm = normalize_url(target_url)
        target_slug = get_slug(target_url)
        
        results = engine.search(query, k=k)
        
        found = False
        for res in results:
            res_norm = normalize_url(res['url'])
            res_slug = get_slug(res['url'])
            
            if res_norm == target_norm or res_slug == target_slug:
                found = True
                break
        
        if found:
            hits += 1
        else:
            # print(f"Miss: {query[:50]}... Expected: {target_url}")
            pass
            
    recall = hits / total
    print(f"\nRecall@{k}: {recall:.4f}")
    
    # Generate Predictions for Test Set
    print("\nGenerating predictions for Test Set...")
    try:
        test_df = pd.read_excel('data/Gen_AI-Dataset.xlsx', sheet_name='Test-Set')
        predictions = []
        
        for index, row in test_df.iterrows():
            query = row['Query']
            results = engine.search(query, k=k)
            
            # Format: Query, Top1_Name, Top1_URL, Top2_Name, Top2_URL, ...
            pred_row = {'Query': query}
            for i, res in enumerate(results):
                pred_row[f'Rank_{i+1}_Name'] = res['name']
                pred_row[f'Rank_{i+1}_URL'] = res['url']
                pred_row[f'Rank_{i+1}_Score'] = res['score']
            
            predictions.append(pred_row)
            
        pred_df = pd.DataFrame(predictions)
        pred_df.to_csv('data/predictions.csv', index=False)
        print("Saved data/predictions.csv")
        
    except Exception as e:
        print(f"Error processing test set: {e}")

if __name__ == "__main__":
    evaluate()

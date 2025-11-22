import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RecommendationEngine:
    def __init__(self, data_path='data/product_catalog.csv', model_name='all-MiniLM-L6-v2'):
        self.data_path = data_path
        self.model_name = model_name
        self.df = None
        self.embeddings = None
        self.model = None
        
        self._load_data()
        self._load_model()
        self._generate_embeddings()

    def _load_data(self):
        if not os.path.exists(self.data_path):
            logging.warning(f"Data file {self.data_path} not found. Initializing empty DataFrame.")
            self.df = pd.DataFrame(columns=['Assessment Name', 'URL', 'Description', 'Category'])
            return

        try:
            self.df = pd.read_csv(self.data_path)
            logging.info(f"Loaded {len(self.df)} assessments from {self.data_path}")
            
            # Fill missing values
            self.df.fillna('', inplace=True)
            
            # Create combined text for embedding
            self.df['combined_text'] = (
                self.df['Assessment Name'] + " " + 
                self.df['Category'] + " " + 
                self.df['Description']
            )
            
        except Exception as e:
            logging.error(f"Error loading data: {e}")
            self.df = pd.DataFrame()

    def _load_model(self):
        try:
            logging.info(f"Loading SentenceTransformer model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
        except Exception as e:
            logging.error(f"Error loading model: {e}")
            raise

    def _generate_embeddings(self):
        if self.df is None or self.df.empty:
            logging.warning("No data to embed.")
            self.embeddings = np.array([])
            return

        logging.info("Generating embeddings for catalog...")
        try:
            self.embeddings = self.model.encode(self.df['combined_text'].tolist(), show_progress_bar=True)
            logging.info("Embeddings generated.")
        except Exception as e:
            logging.error(f"Error generating embeddings: {e}")
            self.embeddings = np.array([])

    def search(self, query, k=5):
        if self.model is None or self.embeddings.size == 0:
            logging.warning("Model or embeddings not ready.")
            return []

        try:
            query_embedding = self.model.encode([query])
            similarities = cosine_similarity(query_embedding, self.embeddings)[0]
            
            # Get top k indices
            top_k_indices = similarities.argsort()[-k:][::-1]
            
            results = []
            for idx in top_k_indices:
                item = self.df.iloc[idx]
                results.append({
                    'name': item['Assessment Name'],
                    'url': item['URL'],
                    'description': item['Description'],
                    'category': item['Category'],
                    'score': float(similarities[idx])
                })
            
            return results
            
        except Exception as e:
            logging.error(f"Error during search: {e}")
            return []

if __name__ == "__main__":
    # Test run
    engine = RecommendationEngine()
    test_query = "python developer"
    results = engine.search(test_query)
    print(f"Results for '{test_query}':")
    for res in results:
        print(f"- {res['name']} ({res['score']:.4f})")

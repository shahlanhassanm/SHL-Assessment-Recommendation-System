import sys
import os
sys.path.append(os.getcwd())
from recommendation_engine import RecommendationEngine
import logging

logging.basicConfig(level=logging.INFO)

try:
    print("Initializing Engine...")
    engine = RecommendationEngine()
    print("Engine Initialized.")
    
    query = "java developer"
    print(f"Searching for: {query}")
    results = engine.search(query)
    print("Results:")
    for res in results:
        print(res)
        
except Exception as e:
    print(f"Error: {e}")

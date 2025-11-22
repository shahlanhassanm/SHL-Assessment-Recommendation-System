# evaluate.py
from recommendation_engine import AssessmentRecommender
import pandas as pd
import numpy as np

def evaluate_model():
    """Comprehensive evaluation"""
    recommender = AssessmentRecommender('shl_assessments.csv')
    
    # Evaluate on training set
    mean_recall = recommender.evaluate_on_train_set()
    
    # Generate test predictions
    recommender.generate_test_predictions()
    
    print(f"\nFinal Mean Recall@10: {mean_recall:.3f}")
    
    return mean_recall

if __name__ == "__main__":
    evaluate_model()

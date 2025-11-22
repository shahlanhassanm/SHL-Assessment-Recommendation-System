import os

class Config:
    # Base directory
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Data files
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    ASSESSMENTS_FILE = os.path.join(DATA_DIR, 'shl_assessments.csv')
    DATASET_FILE = os.path.join(DATA_DIR, 'Gen_AI-Dataset.xlsx')
    PREDICTIONS_FILE = os.path.join(DATA_DIR, 'predictions.csv')
    
    # Model settings
    MODEL_DIR = os.path.join(BASE_DIR, 'models')
    MODEL_FILE = os.path.join(MODEL_DIR, 'recommender_model.pkl')
    
    # Flask settings
    SECRET_KEY = 'shl-recommender-secret-key-2024'
    DEBUG = True

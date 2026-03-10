import os

# Updated to use relative path for portability
DATA_PATH = "data/bank_transactions_data_2.csv"
MODEL_PATH = "models/isolation_forest.pkl"

# It's safer to load this from an environment variable
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyCsk1vB-Hh7xv78aX12O3oaKEfb9cRoYFU")
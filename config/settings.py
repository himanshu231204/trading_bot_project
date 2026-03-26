import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "your_api_key_here")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET", "your_api_secret_here")
API_TESTNET_URL = os.getenv("API_TESTNET_URL", "https://testnet.binancefuture.com")

# Project Configuration
LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# Ensure directories exist
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

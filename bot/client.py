from binance.client import Client

API_KEY = "your_api_key"
API_SECRET = "your_api_secret"

BASE_URL = "https://testnet.binancefuture.com"

def get_client():
    client = Client(API_KEY, API_SECRET)
    client.FUTURES_URL = BASE_URL
    return client
from binance.client import Client
from config.settings import BINANCE_API_KEY, BINANCE_API_SECRET, API_TESTNET_URL

def get_client():
    client = Client(BINANCE_API_KEY, BINANCE_API_SECRET)
    client.FUTURES_URL = API_TESTNET_URL
    return client
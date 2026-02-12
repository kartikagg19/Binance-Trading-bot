
import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

BASE_URL = "https://testnet.binancefuture.com"

def get_client():
    if not API_KEY or not API_SECRET:
        raise Exception("API keys not found")
    client = Client(API_KEY, API_SECRET)
    client.FUTURES_URL = BASE_URL
    return client

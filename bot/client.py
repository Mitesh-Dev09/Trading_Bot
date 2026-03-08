from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def get_client():
    """
    Create Binance Futures Testnet client
    """

    if not API_KEY or not API_SECRET:
        raise Exception("API keys not found. Check .env file")

    client = Client(API_KEY, API_SECRET)

    # Futures Testnet URL
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client
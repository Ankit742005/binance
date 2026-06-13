import os
from binance.client import Client
from binance.enums import *
from dotenv import load_dotenv
from .logging_config import logger

# Load environment variables from .env file
load_dotenv()

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance client configured for the Futures Testnet.
    Requires BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET to be set in the environment.
    """
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API keys are not set in the environment. Please check your .env file.")
        raise ValueError("BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET must be set.")

    # Initialize the client. The testnet=True flag configures it for the Binance Testnet.
    logger.info("Initializing Binance Futures Testnet client...")
    try:
        client = Client(api_key, api_secret, testnet=True)
        # `testnet=True` only redirects the spot API URL; the futures URL still
        # points at production, so it must be overridden explicitly.
        client.FUTURES_URL = Client.FUTURES_TESTNET_URL

        # Ping the server to verify connectivity
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Binance Client or connect to testnet: {e}")
        raise

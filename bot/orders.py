from typing import Dict, Any, Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> Dict[str, Any]:
    """
    Places an order on Binance Futures Testnet.
    """
    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}")
    
    # Construct base order parameters
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    
    # Add conditional parameters based on order type
    if order_type == 'LIMIT':
        if not price:
            raise ValueError("Price must be specified for LIMIT orders.")
        params['price'] = price
        params['timeInForce'] = 'GTC' # Good Till Cancelled is standard for limit orders
        logger.debug(f"Adding LIMIT parameters: price={price}, timeInForce=GTC")
        
    elif order_type == 'STOP_MARKET':
        if not stop_price:
            raise ValueError("Stop Price must be specified for STOP_MARKET orders.")
        params['stopPrice'] = stop_price
        logger.debug(f"Adding STOP_MARKET parameters: stopPrice={stop_price}")

    try:
        logger.info(f"Sending request to Binance API with params: {params}")
        # Call the futures_create_order method
        response = client.futures_create_order(**params)
        
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        logger.debug(f"Full API Response: {response}")
        return response
        
    except BinanceAPIException as e:
        # Catch API specific errors (e.g., insufficient margin, invalid symbol)
        logger.error(f"Binance API Error placing order: Status Code={e.status_code}, Message={e.message}")
        raise
    except BinanceRequestException as e:
        # Catch network/request errors
        logger.error(f"Binance Request Error: {e}")
        raise
    except Exception as e:
        # Catch any other unexpected errors
        logger.error(f"Unexpected error placing order: {e}")
        raise

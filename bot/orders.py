
import logging
from .client import get_client

try:
    client = get_client()
    TESTNET_AVAILABLE = True
except Exception:
    TESTNET_AVAILABLE = False

def place_order(symbol, side, order_type, quantity, price=None):
    logging.info(f"Request: {symbol} {side} {order_type} {quantity} {price}")

    if not TESTNET_AVAILABLE:
        logging.warning("Running in MOCK mode (no API keys)")

        fake_response = {
            "orderId": 123456,
            "symbol": symbol,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else "market"
        }

        logging.info(f"Mock response: {fake_response}")
        return fake_response

    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price required for LIMIT order")

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(f"API response: {order}")
        return order

    except Exception as e:
        logging.error(str(e))
        raise


import argparse
import logging
from bot.logging_config import setup_logging
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type, validate_quantity

setup_logging()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        side = validate_side(args.side.upper())
        order_type = validate_order_type(args.type.upper())
        qty = validate_quantity(args.quantity)

        print("\nOrder Summary")
        print("-------------")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Qty: {qty}")
        print(f"Price: {args.price}")

        order = place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=qty,
            price=args.price
        )

        print("\nOrder Success")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Qty: {order['executedQty']}")

    except Exception as e:
        print(f"\nError: {str(e)}")
        logging.error(str(e))

if __name__ == "__main__":
    main()

import argparse
import logging

from bot.logging_config import setup_logging
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_order_type, validate_quantity

setup_logging()


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        print("\nOrder Request Summary")
        print("----------------------")
        print("Symbol :", symbol)
        print("Side   :", side)
        print("Type   :", order_type)
        print("Qty    :", quantity)

        if order_type == "MARKET":

            order = place_market_order(symbol, side, quantity)

        else:

            if not args.price:
                raise ValueError("Price required for LIMIT order")

            price = float(args.price)

            print("Price  :", price)

            order = place_limit_order(symbol, side, quantity, price)

        print("\nOrder Response")
        print("----------------------")

        print("Order ID:", order.get("orderId"))
        print("Status:", order.get("status"))
        print("Executed Qty:", order.get("executedQty"))

        print("\n✅ Order placed successfully!")

        logging.info(order)

    except Exception as e:

        print("\n❌ Error:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    main()
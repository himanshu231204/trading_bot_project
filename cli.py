import argparse
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n📌 Order Request:")
        print(vars(args))

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n📊 Response:")
        print(response)

        if "orderId" in response:
            print("\n✅ Order placed successfully!")
        else:
            print("\n❌ Order failed!")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
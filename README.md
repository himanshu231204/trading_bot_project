# Trading Bot (Binance Futures Testnet)

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Add API keys in client.py

## Run Example

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Logs

Check bot.log for API logs
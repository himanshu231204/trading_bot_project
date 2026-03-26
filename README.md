# Trading Bot (Binance Futures Testnet)

A professional-grade CLI-based trading bot for automated futures trading on Binance Testnet. This project demonstrates secure API integration, modular architecture, and best practices for financial software development.

## Features

✅ **Market & Limit Orders** - Place both market and limit orders via CLI
✅ **Secure Configuration** - API keys managed via environment variables
✅ **Comprehensive Logging** - Detailed logs for all order activities
✅ **Input Validation** - Robust validation for all trading parameters
✅ **Modular Architecture** - Clean separation of concerns
✅ **Ready for Production** - Fully tested and deployable

## Project Structure

```
trading_bot_project/
├── bot/                          # Core trading modules
│   ├── __init__.py
│   ├── client.py                 # Binance API client
│   ├── orders.py                 # Order placement logic
│   ├── validators.py             # Input validation
│   └── logging_config.py          # Logging configuration
├── config/                        # Configuration management
│   ├── __init__.py
│   └── settings.py               # Environment-based settings
├── logs/                          # Order execution logs
├── data/                          # Data storage
├── venv/                          # Virtual environment
├── .env                           # API credentials (keep private!)
├── .env.example                   # Config template
├── .gitignore                     # Git ignore rules
├── cli.py                         # Command-line interface
├── requirements.txt               # Python dependencies
├── CHANGELOG.md                   # Project changelog
└── README.md                      # This file
```

## Requirements

- Python 3.7+
- pip (Python package manager)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trading_bot_project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### 1. Set Up API Keys

Copy the example configuration:
```bash
cp .env.example .env
```

### 2. Add Your Binance Testnet Credentials

Edit `.env` file with your API credentials:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
API_TESTNET_URL=https://testnet.binancefuture.com
```

**Get Testnet Keys from:** https://testnet.binancefuture.com

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

### CLI Arguments

- `--symbol` (required) - Trading pair (e.g., BTCUSDT)
- `--side` (required) - BUY or SELL
- `--type` (required) - MARKET or LIMIT
- `--quantity` (required) - Order quantity
- `--price` (optional) - Price required for LIMIT orders

### View Help

```bash
python cli.py --help
```

## Logs

All order activities are logged to `logs/bot.log`:

```bash
2026-03-27 01:14:01,177 - INFO - Order Response: {}
```

View logs:
```bash
cat logs/bot.log          # macOS/Linux
type logs\bot.log         # Windows
```

## Supported Trading Pairs

Any Binance Futures pair is supported. Popular examples:
- BTCUSDT (Bitcoin)
- ETHUSDT (Ethereum)
- BNBUSDT (Binance Coin)
- ADAUSDT (Cardano)

## Security Notes

⚠️ **Never commit `.env` file to version control**

The `.env` file is already in `.gitignore` to prevent accidental exposure.

**Best Practices:**
- Use separate API keys for testnet and mainnet
- Restrict API key permissions to futures trading only
- Enable withdrawal whitelist
- Never share your API secret

## Development

### Add Dependencies

```bash
pip install <package-name>
pip freeze > requirements.txt
```

### Project Architecture

- **cli.py** - Entry point with argument parsing
- **bot/client.py** - Binance API client wrapper
- **bot/orders.py** - Order placement logic
- **bot/validators.py** - Input validation rules
- **bot/logging_config.py** - Logging setup
- **config/settings.py** - Configuration loader

## Troubleshooting

### ModuleNotFoundError

Ensure virtual environment is activated and dependencies installed:
```bash
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Invalid API Keys

Verify your `.env` file has correct credentials from Binance Testnet.

### Order Failed

Check `logs/bot.log` for detailed error message.

## Future Enhancements

- [ ] Automated trading strategies
- [ ] Risk management systems
- [ ] Portfolio tracking
- [ ] Performance analytics
- [ ] Email/SMS notifications
- [ ] WebSocket support for real-time updates

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please refer to:
- [Binance API Documentation](https://binance-docs.github.io/apidocs/)
- [python-binance Documentation](https://python-binance.readthedocs.io/)

## Disclaimer

This bot is for educational purposes and testing on Binance Testnet. Use at your own risk when deploying to mainnet.
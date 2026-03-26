# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- Created `config/` directory for configuration files
- Created `logs/` directory for log file storage
- Created `data/` directory for data storage
- Added `config/settings.py` - Configuration manager that loads settings from environment variables
- Added `config/__init__.py` - Python package initialization file
- Added `.env` file - Template for API keys and configuration (user must fill with actual values)
- Added `.env.example` file - Example template for `.env` configuration
- Added `.gitignore` file - Prevents sensitive files (`.env`, `__pycache__`, logs, etc.) from being committed to git
- Added `python-dotenv` to `requirements.txt` for environment variable management
- Created `venv/` virtual environment for isolated Python dependencies

### Changed
- Updated `bot/client.py` - Now uses environment variables from `config.settings` instead of hardcoded API keys
- Updated `bot/logging_config.py` - Now uses LOG_DIR from config settings and stores logs in `logs/` directory
- Updated `requirements.txt` - Added `python-dotenv` dependency

### Security
- API keys are now managed via `.env` file instead of hardcoded in source code
- `.env` file is gitignored to prevent accidental exposure of credentials
- Implemented secure configuration loading through environment variables

### Tested & Verified
- ✅ Project successfully runs with sample market order
- ✅ Logging system working - creates `logs/bot.log` with order details
- ✅ CLI arguments parsed correctly
- ✅ All imports working properly
- ✅ Virtual environment created with all dependencies installed

### How to Setup
1. Virtual environment is ready in `venv/` folder
2. Activate venv: `.\venv\Scripts\Activate.ps1` (Windows PowerShell)
3. Install dependencies: `pip install -r requirements.txt`
4. Update `.env` file with your actual Binance Testnet API credentials
5. Run the bot: `python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001`


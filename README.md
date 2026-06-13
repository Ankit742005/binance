# Binance Futures Testnet Trading Bot

A simplified Python command-line application that places orders on the Binance Futures Testnet (USDT-M).
It uses `typer` for a clean CLI experience and `rich` for beautifully formatted terminal outputs.

## Features
- Place **MARKET** and **LIMIT** orders.
- Place **STOP_MARKET** orders (Bonus feature).
- Supports both **BUY** and **SELL** sides.
- Input validation (Symbol formats, positive quantities/prices).
- Structured application with a clear separation of CLI and API layers.
- Detailed logging of API requests, responses, and errors to `trading_bot.log`.
- Beautiful command-line output with colored tables.

## Project Structure
```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance client wrapper and initialization
    orders.py        # Order placement logic and API interactions
    validators.py    # Input validation functions
    logging_config.py # Logging setup
  cli.py             # CLI entry point using Typer and Rich
  requirements.txt
  .env.example
```

## Setup Instructions

1. **Clone or Extract the Repository**
   Navigate to the project directory in your terminal.

2. **Create a Virtual Environment (Recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**
   - Register a [Binance Futures Testnet](https://testnet.binancefuture.com/) account if you haven't already.
   - Generate your API Key and API Secret.
   - Copy `.env.example` to a new file named `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and paste your Testnet credentials:
     ```env
     BINANCE_TESTNET_API_KEY=your_api_key_here
     BINANCE_TESTNET_API_SECRET=your_api_secret_here
     ```

## How to Run Examples

You can interact with the bot using the `cli.py` script.

### View Help
```bash
python cli.py --help
```

### 1. Place a MARKET Order
Buy 0.01 BTCUSDT at the current market price:
```bash
python cli.py market BTCUSDT BUY 0.01
```

Sell 0.05 ETHUSDT at the current market price:
```bash
python cli.py market ETHUSDT SELL 0.05
```

### 2. Place a LIMIT Order
Buy 0.01 BTCUSDT at a limit price of $30,000:
```bash
python cli.py limit BTCUSDT BUY 0.01 30000
```

Sell 0.1 ETHUSDT at a limit price of $3,500:
```bash
python cli.py limit ETHUSDT SELL 0.1 3500
```

### 3. Place a STOP_MARKET Order (Bonus)
Place a Stop Market Sell order for 0.01 BTCUSDT that triggers if the price drops to $25,000:
```bash
python cli.py stop-market BTCUSDT SELL 0.01 25000
```

## Logging

All API interactions, including request parameters, successful responses, and errors, are logged to `trading_bot.log` in the root directory. You can inspect this file after running commands to see detailed API data.

## Assumptions
- The application assumes you are trading USDT-Margined (USDT-M) contracts.
- Limit orders are automatically placed with `timeInForce='GTC'` (Good Till Cancelled).
- The user has sufficient margin in their testnet account to place the requested orders.

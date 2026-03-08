# Binance Futures Testnet Trading Bot

This is a Python CLI application that places orders on Binance Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL
- CLI based input
- Logging of API requests and responses
- Error handling
- Clean project structure

---

## Setup

### 1 Install Dependencies

pip install -r requirements.txt


### 2 Create .env file

BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key


### 3 Run the Bot

Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001


Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000


---

## Logs

All API activity is saved in:

logs/bot.log

---

## Example Output

Order Request Summary

Symbol : BTCUSDT  
Side   : BUY  
Type   : MARKET  
Qty    : 0.001  

Order Response

Order ID: 123456789  
Status: FILLED  
Executed Qty: 0.001  

Order placed successfully

---

## Assumptions

- Binance Futures Testnet account already created
- API keys configured in .env file
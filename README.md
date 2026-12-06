# CryptoWatchlist CLI

A modular Python command-line app that tracks cryptocurrency prices and 24-hour percentage changes in real time using the Binance Public API, with local JSON persistence.

## Features
- Add and remove USDT trading pairs with custom target alert prices
- Live price and 24-hour % change via Binance `/api/v3/ticker/24hr`
- Automatic save/load using `watchlist.json`

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt

   START THE APP
   python main.py
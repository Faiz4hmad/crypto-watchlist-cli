#Crypto & Crypto watchlist and fetching live price through API
import json
import requests
from coin import Coin

class CryptoWatchlist:
    def __init__(self, filename="watchlist.json"):
        self.filename = filename
        self.coins = []
        self.load_watchlist()

    def _find_coin(self, symbol):
        for crypto in self.coins:
            if crypto.symbol.strip().upper() == symbol.strip().upper():
                return crypto
        return None
    
    def fetch_market_price(self, symbol):
        url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol.upper()}"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                live_price = float(data["lastPrice"])
                change_24h = float(data["priceChangePercent"])
                return live_price, change_24h
            else:
                print(f"Symbol :{symbol.upper()} not found on Binance.")
                return None, None
        except requests.exceptions.RequestException:
            print("Network error: Could not connect to Binance API.")
            return None, None
    
    def add_coin(self, symbol, alert_price):
        # if self._find_coin(symbol) is not None:
        #     print(f"This Coin : {symbol} Already exist in CryptoWatchlist.")
        #     return
        # live_price = self.fetch_live_price(symbol)
        # return live_price
        # if live_price is None:
        #     new_obj = Coin(symbol, alert_price)
        #     self.coins.append(new_obj)
        #     self.fetch_live_price(symbol)
        #     print(f"Symbol : {symbol} Alert price : {alert_price} added to your watchlist.")
        #     self.save_watchlist()
        # Step 1: Stop if the coin is already in your watchlist
        if self._find_coin(symbol) is not None:
            print(f"This Coin : {symbol} already exists in CryptoWatchlist.")
            return

        # Step 2: Check Binance — stop if the symbol is invalid (None)
        live_price, change_24h = self.fetch_market_price(symbol)
        if live_price is None:
            return

        # Step 3: Coin is valid and new — now add and save it
        new_obj = Coin(symbol, alert_price)
        self.coins.append(new_obj)
        print(f"Symbol : {symbol.upper()} | Live Price : {live_price}(24H Change : {change_24h})%| Alert Price : {alert_price} added to your watchlist.")
        self.save_watchlist()
    
    def remove_coin(self, symbol):
        crypto = self._find_coin(symbol)
        if crypto is not None:
            self.coins.remove(crypto)
            self.save_watchlist()
            print(f"Crypto Symbol : {symbol} removed from watch list.")
        else:
            print(f"This crypto symbol {symbol} is not found in your watchlist")
            return
    
    def show_watchlist_live(self):
        # for crypto in self.coins:
        #     self.fetch_live_price(crypto)
        #     crypto.details()
        if not self.coins:
            print("Your watchlist is empty.")
            return
        for crypto in self.coins:
            live_price, change_24h = self.fetch_market_price(crypto.symbol)
            crypto.details(live_price, change_24h)

    def save_watchlist(self):
        data = [c.to_dict() for c in self.coins]
        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_watchlist(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                for item in data:
                    self.coins.append(Coin(item["coin name"], item["alert price"]))
        except (FileNotFoundError, json.JSONDecodeError):
            self.coins = []




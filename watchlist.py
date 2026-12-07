import requests
from coin import Coin
from database import (
    delete_coin,
    fetch_all_coins,
    init_db,
    insert_coin,
    update_alert_price,
)


class CryptoWatchlist:
    def __init__(self):
        init_db()
        self.coins = []
        self.load_watchlist()

    def _find_coin(self, symbol):
        clean_symbol = symbol.strip().upper()
        for crypto in self.coins:
            if crypto.symbol.strip().upper() == clean_symbol:
                return crypto
        return None

    def fetch_market_price(self, symbol):
        clean_symbol = symbol.strip().upper()
        url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={clean_symbol}"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                live_price = float(data["lastPrice"])
                change_24h = float(data["priceChangePercent"])
                return live_price, change_24h
            else:
                print(f"Symbol : {clean_symbol} not found on Binance.")
                return None, None
        except requests.exceptions.RequestException:
            print("Network error: Could not connect to Binance API.")
            return None, None

    def add_coin(self, symbol, alert_price):
        clean_symbol = symbol.strip().upper()
        if self._find_coin(clean_symbol) is not None:
            print(f"This Coin : {clean_symbol} already exists in CryptoWatchlist.")
            return

        live_price, change_24h = self.fetch_market_price(clean_symbol)
        if live_price is None:
            return

        if insert_coin(clean_symbol, alert_price):
            new_obj = Coin(clean_symbol, alert_price)
            self.coins.append(new_obj)
            print(
                f"Symbol : {clean_symbol} | Live Price : {live_price} ({change_24h:+.2f}%) | "
                f"Alert Price : {alert_price} added to your watchlist."
            )
        else:
            print(f"This Coin : {clean_symbol} already exists in CryptoWatchlist.")

    def update_alert(self, symbol, new_alert_price):
        clean_symbol = symbol.strip().upper()
        crypto = self._find_coin(clean_symbol)
        if crypto is None:
            print(f"Symbol : {clean_symbol} not found in your watchlist.")
            return

        if update_alert_price(clean_symbol, new_alert_price):
            crypto.alert_price = float(new_alert_price)
            print(f"Updated alert price for {clean_symbol} to {crypto.alert_price}.")
        else:
            print(f"Could not update alert price for {clean_symbol}.")

    def remove_coin(self, symbol):
        clean_symbol = symbol.strip().upper()
        crypto = self._find_coin(clean_symbol)
        if crypto is None:
            print(f"Symbol : {clean_symbol} not found in your watchlist.")
            return

        delete_coin(clean_symbol)
        self.coins.remove(crypto)
        print(f"Symbol : {clean_symbol} removed from your watchlist.")

    def show_watchlist_live(self):
        if not self.coins:
            print("Your watchlist is empty.")
            return
        for crypto in self.coins:
            live_price, change_24h = self.fetch_market_price(crypto.symbol)
            crypto.details(live_price, change_24h)

    def load_watchlist(self):
        self.coins = []
        rows = fetch_all_coins()
        for symbol, alert_price in rows:
            self.coins.append(Coin(symbol, alert_price))
# Main interface while menu options
from watchlist import CryptoWatchlist

def main():
    watchlist = CryptoWatchlist()
    while True:
        print("\n------------MENU------------")
        print("1. Add a coin\n2. Check live price of any single coin\n3. View full watchlist with live prices\n4. Remove a coin\n5. Exit")

        choice = input("Please select (1 - 5) : ").strip()

        if choice == "1":
            symbol = input("Enter coin symbol (e.g., BTCUSDT) : ").strip().upper()
            alert_str = input(f"Enter alert price for {symbol} : ").strip()
            try:
                alert_price = float(alert_str)
                if alert_price <= 0:
                    print("Alert price must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid price. Please enter a valid number.")
                continue
            watchlist.add_coin(symbol, alert_price)

        elif choice == "2":
            symbol = input("Enter coin symbol to check (e.g., ETHUSDT) : ").strip().upper()
            live_price, change_24h = watchlist.fetch_market_price(symbol)
            if live_price is not None:
                print(f"Live Price of {symbol} : {live_price} USDT")

        elif choice == "3":
            watchlist.show_watchlist_live()

        elif choice == "4":
            symbol = input("Enter coin symbol to remove : ").strip().upper()
            watchlist.remove_coin(symbol)

        elif choice == "5":
            print("Exiting CryptoWatchlist. Goodbye!")
            break

        else:
            print("Please enter a valid input (1 - 5).")

if __name__=="__main__":
    main()


    
# Main interface while menu options
from watchlist import CryptoWatchlist


def get_positive_float(prompt):
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if value <= 0:
                print("Value must be greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    watchlist = CryptoWatchlist()

    while True:
        print("\n-------------MENU-------------")
        print(
            "1. Add a coin\n"
            "2. Check live price of any single coin\n"
            "3. View full watchlist with live prices\n"
            "4. Update alert price\n"
            "5. Remove a coin\n"
            "6. Exit"
        )

        choice = input("Please select (1 - 6) : ").strip()

        if choice == "1":
            symbol = input("Enter coin symbol (e.g., BTCUSDT) : ").strip().upper()
            alert_price = get_positive_float(f"Enter alert price for {symbol} : ")
            watchlist.add_coin(symbol, alert_price)

        elif choice == "2":
            symbol = input("Enter coin symbol to check (e.g., ETHUSDT) : ").strip().upper()
            live_price, change_24h = watchlist.fetch_market_price(symbol)
            if live_price is not None:
                print(
                    f"Live Price of {symbol} : {live_price} "
                    f"(24h Change : {change_24h:+.2f}%) USDT"
                )

        elif choice == "3":
            watchlist.show_watchlist_live()

        elif choice == "4":
            symbol = input("Enter coin symbol to update alert : ").strip().upper()
            new_alert_price = get_positive_float(
                f"Enter new alert price for {symbol} : "
            )
            watchlist.update_alert(symbol, new_alert_price)

        elif choice == "5":
            symbol = input("Enter coin symbol to remove : ").strip().upper()
            watchlist.remove_coin(symbol)

        elif choice == "6":
            print("Exiting CryptoWatchlist. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
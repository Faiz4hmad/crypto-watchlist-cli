# Coin Class Representing a single Coin Class

class Coin:
    def __init__(self, symbol, alert_price):
        self.symbol = symbol.upper()
        self.alert_price = float(alert_price)

    def details(self, live_price=None, change_24h=None):
        if live_price is None:
            return print(f"Live {self.symbol} live data unavailable")
        
        change_text = f"{change_24h:+.2f}%" if change_24h is not None else "N/A"

        if self.alert_price > live_price:
            print(f"Symbol : {self.symbol} || {live_price}  your alert price was : {self.alert_price}({change_text}) ( Alert Price > Live Price )")
        elif self.alert_price < live_price:
            print(f"Symbol : {self.symbol} || {live_price} your alert price was {self.alert_price}({change_text}) ( Alert Price < Live Price )")
        else:
            print(f"Alert price and live price are same : {live_price}({change_text})")
    
    def to_dict(self, live_price=None):
        return {"coin name" : self.symbol, "alert price" : self.alert_price}
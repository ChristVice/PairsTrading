import yfinance as yf
from pprint import pprint


class Stock():
    def __init__(self, ticker: str):
        self.ticker = ticker
        self.data = yf.Ticker(self.ticker)

    def info(self):
        pprint(self.data.info)
    
    def history(self, period:str ="1mo"):
        print(self.data.history(period=period))

    def __str__(self):
        return self.ticker





def main():
    stock_pair = ["MA", "V"] #Mastercard / Visa

    for stock in stock_pair:

        get_stock = Stock(stock)
        # msft.info()
        print("\n\n")
        print(stock+"\n")
        get_stock.history()




if __name__ == "__main__":
    main()

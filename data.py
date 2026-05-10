import numpy as np
import pandas as pd
import matplotlib as plt
import statsmodels.api as sm
import statsmodels.formula.api as smf
import statsmodels.tsa.stattools as smt
import yfinance as yf

from cointegration import Cointegration
from pprint import pprint


class Stock():
    def __init__(self, ticker: str):
        self.ticker = ticker
        self.data = yf.Ticker(self.ticker)

    def info(self):
        pprint(self.data.info)
    
    def history(self, period:str ="2y") -> pd.DataFrame:
        clean_data = self.data.history(period=period).dropna()
        return clean_data

    def close_data(self, period:str = "2y") -> pd.DataFrame:
        data = self.history(period=period)
        return data["Close"]

    def __str__(self):
        return self.ticker





def main():
    stock_pair = ["MA", "V"] #Mastercard / Visa


    stocks_close_data = {} 
    for stock in stock_pair:

        get_stock = Stock(stock)
        # msft.info()
        close_data = get_stock.close_data(period="4y")

        stocks_close_data[stock] = close_data

    stocks_close_data = pd.DataFrame(data=stocks_close_data)
    # print(stocks_close_data)

    results = Cointegration(stocks_close_data).fit(stock_pair[0], stock_pair[1])

    # run ADF test
    ADF_results = smt.adfuller(results.resid)

    from pprint import pprint
    print()
    pprint(ADF_results)









if __name__ == "__main__":
    main()

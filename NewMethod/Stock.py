import yfinance as yf
import pandas as pd
import numpy as np



# models the holdings of an individual stock 

class Stock:
    
    def __init__(self, name):
        self.name = name.upper()
        
        # gets all data from 2000-01-01 to the first of 2025
        data= yf.download(self.name, start='2000-01-03', end="2025-01-01", auto_adjust=False, progress=False)

        # data= yf.download(self.name, period="max", end="2025-01-01", auto_adjust=False, progress=False)
        
        ticker_info = yf.Ticker(self.name).info
        shares_outstanding = ticker_info.get("sharesOutstanding") or ticker_info.get("shares_outstanding")


        # Compute market cap
        
        # chat says this does not produce historically accurate market cap
        data["MarketCap"] = data["Adj Close"] * shares_outstanding

        self.marketcap = data["MarketCap"]
        self.close = data["Adj Close"]
        self.open = data["Open"]
        self.quant = {}
        
        
    def approx(self, current, period=None):
        if not period:
            period = current
                
        data = self.close.iloc[current - period : current + 1].values
        
        prices=np.log(data + 1e-8)
        
        xlen = len(prices)
        
        b, a_ln = np.polyfit(range(xlen), prices, 1)
        
        pred = np.exp(a_ln) * np.exp(b * xlen)
        
        return pred
    
    def quantity(self, day, quantity, price):
        self.quant[day] = [quantity, price]
        
        
    

    
    
    
    
    
    
    
    
class Portfolio:
    
    def __init__(self, companies, rang, ):
        comp=[]
        for i in companies:
            comp.append(Stock(i))
            
        self.companies = comp
        
    # def dca(self):
        
    
    
    
    
apple=Stock('aapl')




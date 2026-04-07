import yfinance as yf
import pandas as pd

ticker='cost'


endyear=2025
endmonth=4
endday=1

startyear=2015
startmonth=1
startday=1





ticker=ticker.upper()
start = f"{startyear}-{startmonth}-{startday}"
end = f"{endyear}-{endmonth}-{endday}"

# Download price data
data = yf.download(ticker, start=start, end=end, auto_adjust=False, progress=False)

# Get shares outstanding (latest only)
# shares_outstanding = yf.Ticker(ticker).info['shares_outstanding']
ticker_info = yf.Ticker(ticker).info
shares_outstanding = ticker_info.get("sharesOutstanding") or ticker_info.get("shares_outstanding")


# Compute market cap
data["MarketCap"] = data["Adj Close"] * shares_outstanding

# Pick columns to keep
export = data[["Open", "Adj Close", "MarketCap"]].reset_index()

# Rename columns for clarity
export = export.rename(columns={"Adj Close": "Close"})

# Save as CSV
export.to_csv(f"data_for_{ticker}.csv", index=False)


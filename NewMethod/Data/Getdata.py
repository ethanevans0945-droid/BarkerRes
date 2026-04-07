import yfinance as yf
import pandas as pd
import numpy as np
import requests
import datetime as dt

# creates a dataframe, the index represents a company

headers = {"User-Agent": "email@gmail.com"}


# get all companies data
companyTickers = requests.get(
    "https://www.sec.gov/files/company_tickers.json"
    , headers=headers)

# turns it into a dataframe
companydata = pd.DataFrame.from_dict(companyTickers.json(), orient='index')

# adds leading seros to CIK numbers
companydata['cik_str'] = companydata['cik_str'].astype(str).str.zfill(10)

# print(companydata.keys())




with open('dates.csv', 'r') as file:
    lines = [line.strip() for line in file]
    
    dates = pd.DataFrame(lines, columns=['date'])
    
    dates['date'] = pd.to_datetime(dates['date'])


index = 5

ticker= companydata['ticker'][index]
cik = companydata['cik_str'][index]

# gets company facts
companyfacts = requests.get(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json', headers=headers)

try:
    companyfac= pd.DataFrame.from_dict(companyfacts.json()['facts']['dei']['EntityCommonStockSharesOutstanding']
                            ['units']['shares'][['end','val']])
except:
    companyfac= pd.DataFrame.from_dict(companyfacts.json()['facts']['dei']['EntityPublicFloat']['units']['USD'])[['end','val']]


companyfac = companyfac.sort_values('end')


companyfac = (
    companyfac
    .drop_duplicates(subset="end", keep="last")
    .reset_index(drop=True)
)

data= yf.download(ticker, start='2000-01-03', end="2025-01-01", auto_adjust=False, progress=False)
data.columns = data.columns.get_level_values(0)

data['date']= data.index.to_pydatetime()

data=data[['date', 'Close']]






# Ensure 'end' is datetime and set as index
companyfac['end'] = pd.to_datetime(companyfac['end'])


companyfac = companyfac.set_index('end')

# Reindex to all dates
companyfac = companyfac.reindex(dates['date'])
companyfac['val'] = companyfac['val'].ffill()



# Reset index and rename
companyfac = companyfac.reset_index().rename(columns={'index': 'end'})


merged= data.merge(companyfac[['date', 'val']], on='date', how= 'left')
merged['val']= merged['val'].ffill()


merged['marketcap']= merged['Close']* merged['val']
# merged=merged[['date','Close', 'marketcap']]




# merged['Close']= merged['Close'].round(2)
# merged['marketcap']=merged['marketcap'].round(2)

merged.to_csv(f'{ticker}.csv', index=False)






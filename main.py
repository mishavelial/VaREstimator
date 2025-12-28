import yfinance as yf
import pandas as pd
import numpy as np

df = yf.download(tickers='SPY', start='2018-01-01', end='2025-12-23')
df.to_csv('SPY.csv')
df = pd.read_csv('SPY.csv')

items = ['Open', 'High', 'Low', 'Volume']
df.drop(columns = items, inplace=True)

df.columns = df.iloc[0]
df = df[1:].reset_index(drop=True)
df.drop(index = 0, inplace=True)

#df['SPY DR'] = np.log(df['SPY']).diff().dropna()
print(df.columns)
print(df['SPY'].head())
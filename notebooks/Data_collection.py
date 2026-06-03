import yfinance as yf
import pandas as pd
import os

stocks = [
    # IT / Tech
    'TCS.NS', 'INFY.NS', 'WIPRO.NS', 'HCLTECH.NS', 'TECHM.NS',

    # Banking & Finance
    'HDFCBANK.NS', 'ICICIBANK.NS', 'SBIN.NS', 'AXISBANK.NS', 'KOTAKBANK.NS',

    # Energy & Oil
    'RELIANCE.NS', 'ONGC.NS', 'POWERGRID.NS', 'NTPC.NS',

    # FMCG / Consumer
    'HINDUNILVR.NS', 'ITC.NS', 'NESTLEIND.NS', 'BRITANNIA.NS',

    # Auto
    
     'MARUTI.NS', 'BAJAJ-AUTO.NS', 'HEROMOTOCO.NS',

    # Pharma
    'SUNPHARMA.NS', 'DRREDDY.NS', 'CIPLA.NS',

    # Metals & Infra
    'TATASTEEL.NS', 'JSWSTEEL.NS', 'ULTRACEMCO.NS', 'LT.NS',

    # Indices
    '^NSEI', '^BSESN'
]
os.makedirs('data/raw', exist_ok=True)

for stock in stocks:
    path = f'data/raw/{stock}.csv'

    if os.path.exists(path):
        print(f"Skipping {stock}, already exists")
        continue

    try:
        print(f"Downloading {stock}...")
        df = yf.download(stock, start='2020-01-01', end='2025-01-01')
        df.to_csv(path)
        print(f"  Done: {len(df)} rows | {df.index[0].date()} to {df.index[-1].date()}")
    except Exception as e:
        print(f"  Failed: {e}")
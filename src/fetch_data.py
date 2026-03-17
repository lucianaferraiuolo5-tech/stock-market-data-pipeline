import yfinance as yf
import pandas as pd

def fetch_data(tickers):
    print("Downloading data (multi-ticker, tidy format)...")

    
    data = yf.download(tickers, period="5d", interval="1h", group_by="ticker")

   
    data = data.stack(level=0).rename_axis(["Datetime", "ticker"]).reset_index()

   
    data = data[["Datetime", "ticker", "Open", "High", "Low", "Close", "Volume"]]

    return data

def fetch_data(tickers):
    try:
        print("Downloading data (multi-ticker, tidy format)...")

        data = yf.download(tickers, period="5d", interval="1h", group_by="ticker")

        data = data.stack(level=0).rename_axis(["Datetime", "ticker"]).reset_index()

        data = data[["Datetime", "ticker", "Open", "High", "Low", "Close", "Volume"]]

        return data

    except Exception as e:
        raise Exception(f"Error fetching data: {e}")
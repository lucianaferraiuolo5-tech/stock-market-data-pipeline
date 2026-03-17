import pandas as pd

def process_data(df):
    try:
        df = df.copy()

        
        if df.empty:
            raise ValueError("DataFrame is empty")

        
        df = df.sort_values(by=["ticker", "Datetime"])

        
        df["daily_return"] = df.groupby("ticker")["Close"].pct_change()

        
        stats = df.groupby("ticker")["Close"].agg(["mean", "max", "min"]).reset_index()

        
        stats.columns = ["ticker", "avg_price", "max_price", "min_price"]

        
        print("\nSTATS GENERADAS:")
        print(stats.head())

        return df, stats

    except Exception as e:
        raise Exception(f"Error processing data: {e}")
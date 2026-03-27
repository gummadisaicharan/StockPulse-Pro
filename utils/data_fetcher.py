import yfinance as yf
import pandas as pd
from typing import Optional, Dict

def fetch_stock_data(ticker: str, period: str = "1y", interval: str = "1d") -> Optional[pd.DataFrame]:
    """Fetch OHLCV data for a single ticker."""
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)
        if df.empty:
            return None
        df.index = pd.to_datetime(df.index)
        df.index = df.index.tz_localize(None)  # remove tz for cleaner plotting
        return df
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")
        return None


def fetch_multiple_stocks(tickers: list, period: str = "1y") -> Dict[str, pd.DataFrame]:
    """Fetch data for multiple tickers for comparison."""
    result = {}
    for t in tickers:
        df = fetch_stock_data(t, period=period)
        if df is not None and not df.empty:
            result[t] = df
    return result


def get_stock_info(ticker: str) -> dict:
    """Fetch company metadata and fundamentals."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info or {}
        return info
    except:
        return {}

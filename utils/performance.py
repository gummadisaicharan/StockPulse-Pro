import pandas as pd
import numpy as np

def calculate_performance_summary(df: pd.DataFrame, info: dict) -> dict:
    if df is None or df.empty:
        return {}

    close = df["Close"]
    current = float(close.iloc[-1])
    prev    = float(close.iloc[-2]) if len(close) > 1 else current
    day_chg = ((current - prev) / prev) * 100

    period_return = ((current / float(close.iloc[0])) - 1) * 100

    # Annualized volatility
    daily_returns = close.pct_change().dropna()
    volatility = float(daily_returns.std() * np.sqrt(252) * 100)

    # Sharpe (rf = 4.5%)
    rf_daily = 0.045 / 252
    sharpe = float(((daily_returns.mean() - rf_daily) / daily_returns.std()) * np.sqrt(252)) if daily_returns.std() > 0 else 0

    # Max drawdown
    rolling_max = close.cummax()
    drawdown    = (close - rolling_max) / rolling_max
    max_dd      = float(drawdown.min() * 100)

    # 52W range
    week52_hi = float(close.rolling(252).max().iloc[-1]) if len(close) >= 252 else float(close.max())
    week52_lo = float(close.rolling(252).min().iloc[-1]) if len(close) >= 252 else float(close.min())

    volume = df["Volume"].iloc[-1] if "Volume" in df.columns else "N/A"

    return {
        "Current Price":     round(current, 2),
        "Day Change %":      round(day_chg, 2),
        "Period Return %":   round(period_return, 2),
        "Annualized Vol %":  round(volatility, 2),
        "Sharpe Ratio":      round(sharpe, 3),
        "Max Drawdown %":    round(max_dd, 2),
        "52W High":          round(week52_hi, 2),
        "52W Low":           round(week52_lo, 2),
        "Volume":            volume,
        "Avg Volume (20d)":  round(float(df["Volume"].rolling(20).mean().iloc[-1])) if "Volume" in df.columns else "N/A",
    }

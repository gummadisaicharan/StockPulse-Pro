import pandas as pd

def generate_signals(df: pd.DataFrame) -> pd.DataFrame:
    """Generate BUY/SELL/HOLD signals from indicators."""
    rows = []

    def last(col):
        return float(df[col].iloc[-1]) if col in df.columns and not df[col].isna().all() else None

    # RSI Signal
    rsi = last("RSI_14")
    if rsi is not None:
        sig = "BUY" if rsi < 30 else ("SELL" if rsi > 70 else "HOLD")
        rows.append({"Indicator": "RSI (14)", "Value": f"{rsi:.1f}", "Signal": sig, "Reason": f"{'Oversold' if sig=='BUY' else 'Overbought' if sig=='SELL' else 'Neutral'}"})

    # MACD Signal
    macd = last("MACD"); signal = last("MACD_Signal")
    if macd is not None and signal is not None:
        sig = "BUY" if macd > signal else "SELL"
        rows.append({"Indicator": "MACD", "Value": f"{macd:.3f}", "Signal": sig, "Reason": f"MACD {'above' if sig=='BUY' else 'below'} signal"})

    # SMA 20/50 Crossover
    sma20 = last("SMA_20"); sma50 = last("SMA_50")
    if sma20 is not None and sma50 is not None:
        sig = "BUY" if sma20 > sma50 else "SELL"
        rows.append({"Indicator": "SMA 20/50", "Value": f"{sma20:.2f} / {sma50:.2f}", "Signal": sig, "Reason": "Golden cross" if sig == "BUY" else "Death cross"})

    # Price vs SMA 200
    close = float(df["Close"].iloc[-1]); sma200 = last("SMA_200")
    if sma200 is not None:
        sig = "BUY" if close > sma200 else "SELL"
        rows.append({"Indicator": "Price vs SMA200", "Value": f"{close:.2f} / {sma200:.2f}", "Signal": sig, "Reason": f"Price {'above' if sig=='BUY' else 'below'} long-term average"})

    # Bollinger Band
    bb_upper = last("BB_Upper"); bb_lower = last("BB_Lower")
    if bb_upper is not None and bb_lower is not None:
        if close > bb_upper: sig, reason = "SELL", "Price above upper band"
        elif close < bb_lower: sig, reason = "BUY", "Price below lower band"
        else: sig, reason = "HOLD", "Price within bands"
        rows.append({"Indicator": "Bollinger Bands", "Value": f"{close:.2f}", "Signal": sig, "Reason": reason})

    # Stochastic
    stoch_k = last("Stoch_K"); stoch_d = last("Stoch_D")
    if stoch_k is not None:
        sig = "BUY" if stoch_k < 20 else ("SELL" if stoch_k > 80 else "HOLD")
        rows.append({"Indicator": "Stochastic %K", "Value": f"{stoch_k:.1f}", "Signal": sig, "Reason": f"{'Oversold' if sig=='BUY' else 'Overbought' if sig=='SELL' else 'Neutral zone'}"})

    return pd.DataFrame(rows)

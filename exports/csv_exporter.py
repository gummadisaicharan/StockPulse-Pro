import pandas as pd
import io

def export_to_csv(df: pd.DataFrame, ticker: str, only_indicators: bool = False) -> bytes:
    """Export DataFrame to CSV bytes for Streamlit download."""
    buf = io.StringIO()

    if only_indicators:
        indicator_cols = [c for c in df.columns if any(
            c.startswith(p) for p in ["SMA","EMA","RSI","MACD","BB_","ATR","Stoch","VWAP"]
        )]
        export_df = df[indicator_cols].dropna(how="all")
    else:
        export_df = df

    export_df.index.name = "Date"
    export_df.to_csv(buf)
    return buf.getvalue().encode("utf-8")

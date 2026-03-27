import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

# ─── Theme Configs ─────────────────────────────────────────────────────────────
DARK = dict(
    paper_bgcolor="#0a0e1a", plot_bgcolor="#0d1320",
    gridcolor="#1a2540", font_color="#e2e8f0",
    up_color="#10b981", down_color="#ef4444",
    line_color="#00d4ff"
)
LIGHT = dict(
    paper_bgcolor="#f8fafc", plot_bgcolor="#ffffff",
    gridcolor="#e2e8f0", font_color="#1e293b",
    up_color="#059669", down_color="#dc2626",
    line_color="#7c3aed"
)

def _get_theme(theme_name: str) -> dict:
    return DARK if theme_name == "Dark" else LIGHT

def _base_layout(theme: dict, height: int = 500) -> dict:
    return dict(
        paper_bgcolor=theme["paper_bgcolor"],
        plot_bgcolor=theme["plot_bgcolor"],
        font=dict(family="Syne", color=theme["font_color"], size=12),
        height=height,
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0.3)", bordercolor=theme["gridcolor"],
            borderwidth=1, font=dict(size=11)
        ),
        xaxis=dict(
            showgrid=True, gridcolor=theme["gridcolor"],
            showline=False, tickfont=dict(size=10),
            rangeslider=dict(visible=False)
        ),
        yaxis=dict(
            showgrid=True, gridcolor=theme["gridcolor"],
            showline=False, tickfont=dict(size=10),
            tickprefix="$"
        ),
        hovermode="x unified",
        hoverlabel=dict(
            bgcolor=theme["paper_bgcolor"],
            bordercolor=theme["gridcolor"],
            font=dict(family="Space Mono", size=11)
        )
    )


def plot_candlestick(df, ticker: str, indicators: list, chart_type: str = "Candlestick", theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    fig = go.Figure()

    if chart_type == "Candlestick":
        fig.add_trace(go.Candlestick(
            x=df.index, open=df["Open"], high=df["High"],
            low=df["Low"], close=df["Close"],
            name=ticker,
            increasing_line_color=t["up_color"], increasing_fillcolor=t["up_color"],
            decreasing_line_color=t["down_color"], decreasing_fillcolor=t["down_color"],
            line=dict(width=1)
        ))
    elif chart_type == "Line":
        fig.add_trace(go.Scatter(
            x=df.index, y=df["Close"], mode="lines",
            name=ticker, line=dict(color=t["line_color"], width=2)
        ))
    elif chart_type == "Area":
        fig.add_trace(go.Scatter(
            x=df.index, y=df["Close"], mode="lines",
            name=ticker,
            line=dict(color=t["line_color"], width=2),
            fill="tozeroy",
            fillcolor=f"rgba(0,212,255,0.08)"
        ))

    # Overlays
    colors = {"SMA 20": "#f59e0b", "SMA 50": "#8b5cf6", "SMA 200": "#ec4899",
              "EMA 12": "#06b6d4", "EMA 26": "#84cc16", "VWAP": "#f97316"}
    col_map = {"SMA 20": "SMA_20", "SMA 50": "SMA_50", "SMA 200": "SMA_200",
               "EMA 12": "EMA_12", "EMA 26": "EMA_26", "VWAP": "VWAP"}

    for ind in indicators:
        if ind == "Bollinger Bands":
            if "BB_Upper" in df.columns:
                fig.add_trace(go.Scatter(x=df.index, y=df["BB_Upper"], name="BB Upper",
                    line=dict(color="#94a3b8", width=1, dash="dot")))
                fig.add_trace(go.Scatter(x=df.index, y=df["BB_Lower"], name="BB Lower",
                    line=dict(color="#94a3b8", width=1, dash="dot"),
                    fill="tonexty", fillcolor="rgba(148,163,184,0.05)"))
                fig.add_trace(go.Scatter(x=df.index, y=df["BB_Middle"], name="BB Mid",
                    line=dict(color="#94a3b8", width=1)))
        elif ind in col_map and col_map[ind] in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index, y=df[col_map[ind]], name=ind,
                line=dict(color=colors.get(ind, "#ffffff"), width=1.5)
            ))

    layout = _base_layout(t, height=500)
    layout["title"] = dict(
        text=f"<b>{ticker}</b> — Price Chart",
        font=dict(size=14, family="Syne", color=t["font_color"]),
        x=0.01
    )
    fig.update_layout(**layout)
    return fig


def plot_volume(df, ticker: str, theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    colors = [t["up_color"] if c >= o else t["down_color"]
              for c, o in zip(df["Close"], df["Open"])]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df.index, y=df["Volume"],
        name="Volume", marker_color=colors,
        opacity=0.8
    ))

    # Volume MA
    vol_ma = df["Volume"].rolling(20).mean()
    fig.add_trace(go.Scatter(
        x=df.index, y=vol_ma, name="Vol MA(20)",
        line=dict(color="#f59e0b", width=1.5, dash="dash")
    ))

    layout = _base_layout(t, height=200)
    layout["yaxis"]["tickprefix"] = ""
    layout["title"] = dict(text="Volume", font=dict(size=13, family="Syne", color=t["font_color"]), x=0.01)
    fig.update_layout(**layout)
    return fig


def plot_rsi(df, theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    fig = go.Figure()

    if "RSI_14" not in df.columns:
        return fig

    rsi = df["RSI_14"]

    # Color gradient based on value
    fig.add_trace(go.Scatter(
        x=df.index, y=rsi, name="RSI(14)",
        line=dict(color="#00d4ff", width=2),
        fill="tozeroy", fillcolor="rgba(0,212,255,0.05)"
    ))

    # Overbought / oversold zones
    fig.add_hrect(y0=70, y1=100, fillcolor="rgba(239,68,68,0.08)", line_width=0)
    fig.add_hrect(y0=0,  y1=30,  fillcolor="rgba(16,185,129,0.08)", line_width=0)
    fig.add_hline(y=70, line=dict(color="#ef4444", width=1, dash="dash"))
    fig.add_hline(y=30, line=dict(color="#10b981", width=1, dash="dash"))
    fig.add_hline(y=50, line=dict(color="#64748b", width=0.5, dash="dot"))

    layout = _base_layout(t, height=240)
    layout["yaxis"]["tickprefix"] = ""
    layout["yaxis"]["range"] = [0, 100]
    layout["title"] = dict(text="RSI (14)", font=dict(size=13, family="Syne", color=t["font_color"]), x=0.01)
    fig.update_layout(**layout)
    return fig


def plot_macd(df, theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    fig = go.Figure()

    if "MACD" not in df.columns:
        return fig

    hist_colors = [t["up_color"] if v >= 0 else t["down_color"] for v in df["MACD_Hist"].fillna(0)]
    fig.add_trace(go.Bar(x=df.index, y=df["MACD_Hist"], name="Histogram", marker_color=hist_colors, opacity=0.7))
    fig.add_trace(go.Scatter(x=df.index, y=df["MACD"], name="MACD", line=dict(color="#00d4ff", width=1.8)))
    fig.add_trace(go.Scatter(x=df.index, y=df["MACD_Signal"], name="Signal", line=dict(color="#f59e0b", width=1.8)))
    fig.add_hline(y=0, line=dict(color="#64748b", width=0.5))

    layout = _base_layout(t, height=240)
    layout["yaxis"]["tickprefix"] = ""
    layout["title"] = dict(text="MACD", font=dict(size=13, family="Syne", color=t["font_color"]), x=0.01)
    fig.update_layout(**layout)
    return fig


def plot_bollinger(df, ticker: str, theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    fig = go.Figure()

    if "BB_Upper" not in df.columns:
        return fig

    fig.add_trace(go.Scatter(x=df.index, y=df["BB_Upper"], name="Upper Band",
        line=dict(color="#94a3b8", width=1, dash="dot")))
    fig.add_trace(go.Scatter(x=df.index, y=df["BB_Lower"], name="Lower Band",
        line=dict(color="#94a3b8", width=1, dash="dot"),
        fill="tonexty", fillcolor="rgba(148,163,184,0.06)"))
    fig.add_trace(go.Scatter(x=df.index, y=df["BB_Middle"], name="Middle Band",
        line=dict(color="#94a3b8", width=1)))
    fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name=ticker,
        line=dict(color=t["line_color"], width=2)))

    layout = _base_layout(t, height=320)
    layout["title"] = dict(text="Bollinger Bands (20, 2σ)", font=dict(size=13, family="Syne", color=t["font_color"]), x=0.01)
    fig.update_layout(**layout)
    return fig


def plot_comparison(data: dict, tickers: list, theme_name: str = "Dark") -> go.Figure:
    t = _get_theme(theme_name)
    fig = go.Figure()

    palette = ["#00d4ff","#7c3aed","#10b981","#f59e0b","#ec4899","#f97316"]

    for i, ticker in enumerate(tickers):
        if ticker not in data or data[ticker].empty:
            continue
        close = data[ticker]["Close"]
        # Normalize to % return from start
        normalized = ((close / close.iloc[0]) - 1) * 100
        fig.add_trace(go.Scatter(
            x=close.index, y=normalized,
            name=ticker,
            line=dict(color=palette[i % len(palette)], width=2),
            hovertemplate=f"<b>{ticker}</b>: %{{y:.2f}}%<extra></extra>"
        ))

    fig.add_hline(y=0, line=dict(color="#64748b", width=0.5, dash="dot"))

    layout = _base_layout(t, height=420)
    layout["yaxis"]["tickprefix"] = ""
    layout["yaxis"]["ticksuffix"] = "%"
    layout["title"] = dict(text="Normalized Return Comparison (%)", font=dict(size=13, family="Syne", color=t["font_color"]), x=0.01)
    fig.update_layout(**layout)
    return fig

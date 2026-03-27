import streamlit as st
st.set_page_config(
    page_title="StockPulse Pro",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from utils.data_fetcher import fetch_stock_data, fetch_multiple_stocks, get_stock_info
from utils.indicators import (
    calculate_sma, calculate_ema, calculate_rsi,
    calculate_macd, calculate_bollinger_bands, calculate_atr,
    calculate_stochastic, calculate_vwap
)
from utils.performance import calculate_performance_summary
from utils.sentiment import get_news_sentiment
from exports.csv_exporter import export_to_csv
from exports.report_generator import generate_pdf_report
from components.charts import (
    plot_candlestick, plot_volume, plot_rsi,
    plot_macd, plot_bollinger, plot_comparison
)
from components.metrics import display_metrics
from components.sidebar import render_sidebar

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

:root {
    --bg: #0a0e1a;
    --surface: #111827;
    --border: #1f2d45;
    --accent: #00d4ff;
    --accent2: #7c3aed;
    --green: #10b981;
    --red: #ef4444;
    --text: #e2e8f0;
    --muted: #64748b;
}

html, body, [class*="css"] { font-family: 'Syne', sans-serif; }
.stApp { background: var(--bg); color: var(--text); }
.block-container { padding: 1.5rem 2rem; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #111827 0%, #0f172a 100%);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s;
}
.metric-card:hover { transform: translateY(-2px); }
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
}
.metric-label { font-size: 0.72rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.1em; font-family: 'Space Mono', monospace; }
.metric-value { font-size: 1.6rem; font-weight: 800; margin: 0.3rem 0 0.2rem; color: var(--text); }
.metric-change { font-size: 0.82rem; font-family: 'Space Mono', monospace; }
.positive { color: var(--green); }
.negative { color: var(--red); }

/* Section headers */
.section-header {
    font-size: 1rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--accent);
    margin: 1.5rem 0 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-header::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface);
    border-radius: 10px;
    padding: 4px;
    gap: 2px;
    border: 1px solid var(--border);
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: var(--muted);
    border-radius: 7px;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.05em;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, var(--accent2), #4f46e5) !important;
    color: white !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--accent2), #4f46e5);
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.05em;
    padding: 0.5rem 1.2rem;
    transition: all 0.2s;
}
.stButton > button:hover {
    opacity: 0.85;
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(124,58,237,0.4);
}

/* Download buttons */
.stDownloadButton > button {
    background: linear-gradient(135deg, #065f46, #047857);
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
}

/* Inputs */
.stTextInput > div > div > input,
.stSelectbox > div > div > div,
.stMultiSelect > div > div > div {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'Space Mono', monospace !important;
}

/* Slider */
.stSlider > div > div { color: var(--accent) !important; }

/* Plotly charts */
.js-plotly-plot { border-radius: 12px; overflow: hidden; }

/* Alerts & info */
.stAlert { border-radius: 10px; border: 1px solid var(--border); }

/* Spinner */
.stSpinner > div { border-top-color: var(--accent) !important; }

/* Logo / title area */
.logo-area {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 1.5rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid var(--border);
}
.logo-pulse {
    width: 36px; height: 36px;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem;
    animation: pulse 2s ease-in-out infinite;
}
@keyframes pulse {
    0%,100% { box-shadow: 0 0 0 0 rgba(0,212,255,0.3); }
    50% { box-shadow: 0 0 0 8px rgba(0,212,255,0); }
}
.logo-title { font-size: 1.3rem; font-weight: 800; color: var(--text); }
.logo-sub { font-size: 0.7rem; color: var(--muted); font-family: 'Space Mono', monospace; letter-spacing: 0.1em; }

/* News sentiment badge */
.sentiment-badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    letter-spacing: 0.05em;
}
.bull { background: rgba(16,185,129,0.15); color: var(--green); border: 1px solid rgba(16,185,129,0.3); }
.bear { background: rgba(239,68,68,0.15); color: var(--red); border: 1px solid rgba(239,68,68,0.3); }
.neutral { background: rgba(100,116,139,0.15); color: var(--muted); border: 1px solid rgba(100,116,139,0.3); }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ───────────────────────────────────────────────────────────────────
config = render_sidebar()

ticker     = config["ticker"]
compare    = config["compare"]
period     = config["period"]
interval   = config["interval"]
indicators = config["indicators"]
theme      = config["theme"]

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="logo-area">
    <div class="logo-pulse">📈</div>
    <div>
        <div class="logo-title">StockPulse <span style="color:#00d4ff">Pro</span></div>
        <div class="logo-sub">REAL-TIME MARKET INTELLIGENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)

if not ticker:
    st.markdown("""
    <div style="text-align:center; padding: 5rem 0; color: #64748b;">
        <div style="font-size:4rem; margin-bottom:1rem;">🔍</div>
        <div style="font-size:1.2rem; font-weight:600; color:#e2e8f0;">Enter a stock ticker to begin analysis</div>
        <div style="font-size:0.85rem; margin-top:0.5rem; font-family:'Space Mono',monospace;">
            Try AAPL · TSLA · MSFT · GOOGL · AMZN
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ─── Fetch Data ────────────────────────────────────────────────────────────────
with st.spinner(f"Fetching data for **{ticker.upper()}**..."):
    df = fetch_stock_data(ticker, period=period, interval=interval)
    info = get_stock_info(ticker)

if df is None or df.empty:
    st.error(f"❌ Could not fetch data for **{ticker.upper()}**. Check the ticker symbol.")
    st.stop()

# ─── Add Indicators ────────────────────────────────────────────────────────────
df = calculate_sma(df, [20, 50, 200])
df = calculate_ema(df, [12, 26])
df = calculate_rsi(df)
df = calculate_macd(df)
df = calculate_bollinger_bands(df)
df = calculate_atr(df)
df = calculate_stochastic(df)
df = calculate_vwap(df)

# ─── Performance Summary ───────────────────────────────────────────────────────
perf = calculate_performance_summary(df, info)

# ─── Top Metrics Row ───────────────────────────────────────────────────────────
display_metrics(perf, info)

# ─── Main Tabs ─────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Chart Analysis",
    "🔬 Technical Indicators",
    "📰 News & Sentiment",
    "📈 Comparison",
    "📋 Data & Export"
])

# ══════════════════════════════════════════════════════════════════════
# TAB 1 — CHART ANALYSIS
# ══════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">📊 Price Chart</div>', unsafe_allow_html=True)

    chart_type = st.radio("Chart Type", ["Candlestick", "Line", "Area"], horizontal=True)

    fig = plot_candlestick(df, ticker, indicators, chart_type, theme)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">📦 Volume Analysis</div>', unsafe_allow_html=True)
    fig_vol = plot_volume(df, ticker, theme)
    st.plotly_chart(fig_vol, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════
# TAB 2 — TECHNICAL INDICATORS
# ══════════════════════════════════════════════════════════════════════
with tab2:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-header">RSI (14)</div>', unsafe_allow_html=True)
        fig_rsi = plot_rsi(df, theme)
        st.plotly_chart(fig_rsi, use_container_width=True)

    with col2:
        st.markdown('<div class="section-header">MACD</div>', unsafe_allow_html=True)
        fig_macd = plot_macd(df, theme)
        st.plotly_chart(fig_macd, use_container_width=True)

    st.markdown('<div class="section-header">Bollinger Bands</div>', unsafe_allow_html=True)
    fig_bb = plot_bollinger(df, ticker, theme)
    st.plotly_chart(fig_bb, use_container_width=True)

    # Indicator Signals Table
    st.markdown('<div class="section-header">⚡ Signal Summary</div>', unsafe_allow_html=True)
    from utils.signals import generate_signals
    signals_df = generate_signals(df)
    st.dataframe(
        signals_df.style.applymap(
            lambda v: "color: #10b981" if v == "BUY" else ("color: #ef4444" if v == "SELL" else "color: #64748b"),
            subset=["Signal"]
        ),
        use_container_width=True
    )

# ══════════════════════════════════════════════════════════════════════
# TAB 3 — NEWS & SENTIMENT
# ══════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">📰 Latest News & Sentiment Analysis</div>', unsafe_allow_html=True)
    news_data = get_news_sentiment(ticker)
    if news_data:
        for item in news_data:
            badge_class = "bull" if item["sentiment"] > 0.1 else ("bear" if item["sentiment"] < -0.1 else "neutral")
            badge_text  = "BULLISH" if item["sentiment"] > 0.1 else ("BEARISH" if item["sentiment"] < -0.1 else "NEUTRAL")
            score_color = "#10b981" if item["sentiment"] > 0 else ("#ef4444" if item["sentiment"] < 0 else "#64748b")
            st.markdown(f"""
            <div class="metric-card" style="margin-bottom:0.8rem;">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div style="flex:1; margin-right:1rem;">
                        <div style="font-size:0.95rem; font-weight:600; color:#e2e8f0; margin-bottom:0.3rem;">{item['title']}</div>
                        <div style="font-size:0.72rem; color:#64748b; font-family:'Space Mono',monospace;">{item['publisher']} · {item['time']}</div>
                    </div>
                    <div style="text-align:right; flex-shrink:0;">
                        <span class="sentiment-badge {badge_class}">{badge_text}</span>
                        <div style="font-size:0.75rem; color:{score_color}; font-family:'Space Mono',monospace; margin-top:0.3rem;">
                            Score: {item['sentiment']:+.3f}
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No recent news found for this ticker.")

    # Aggregate sentiment gauge
    if news_data:
        avg_sentiment = sum(i["sentiment"] for i in news_data) / len(news_data)
        st.markdown('<div class="section-header">🎯 Aggregate Sentiment</div>', unsafe_allow_html=True)
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=avg_sentiment,
            title={"text": "Market Sentiment Score", "font": {"color": "#e2e8f0", "family": "Syne"}},
            number={"font": {"color": "#e2e8f0"}, "valueformat": ".3f"},
            gauge={
                "axis": {"range": [-1, 1], "tickcolor": "#64748b", "tickfont": {"color": "#64748b"}},
                "bar": {"color": "#00d4ff"},
                "bgcolor": "#111827",
                "bordercolor": "#1f2d45",
                "steps": [
                    {"range": [-1, -0.3], "color": "rgba(239,68,68,0.2)"},
                    {"range": [-0.3, 0.3], "color": "rgba(100,116,139,0.1)"},
                    {"range": [0.3, 1], "color": "rgba(16,185,129,0.2)"},
                ],
                "threshold": {"line": {"color": "#7c3aed", "width": 3}, "thickness": 0.75, "value": avg_sentiment}
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="#0a0e1a", plot_bgcolor="#0a0e1a",
            font={"family": "Syne", "color": "#e2e8f0"},
            height=280, margin=dict(l=30, r=30, t=60, b=20)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════
# TAB 4 — COMPARISON
# ══════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">📈 Multi-Stock Comparison</div>', unsafe_allow_html=True)

    all_tickers = [ticker] + [t.strip().upper() for t in compare if t.strip()]
    if len(all_tickers) < 2:
        st.info("Add comparison tickers in the sidebar to compare multiple stocks.")
    else:
        compare_data = fetch_multiple_stocks(all_tickers, period=period)
        if compare_data:
            fig_cmp = plot_comparison(compare_data, all_tickers, theme)
            st.plotly_chart(fig_cmp, use_container_width=True)

            # Correlation matrix
            st.markdown('<div class="section-header">🔗 Correlation Matrix</div>', unsafe_allow_html=True)
            returns_df = pd.DataFrame({t: compare_data[t]["Close"].pct_change() for t in all_tickers if t in compare_data}).dropna()
            corr = returns_df.corr()
            fig_corr = go.Figure(go.Heatmap(
                z=corr.values, x=corr.columns, y=corr.index,
                colorscale=[[0,"#ef4444"],[0.5,"#1f2d45"],[1,"#10b981"]],
                zmin=-1, zmax=1,
                text=[[f"{v:.2f}" for v in row] for row in corr.values],
                texttemplate="%{text}",
                textfont={"family":"Space Mono","size":11},
                hoverongaps=False
            ))
            fig_corr.update_layout(
                paper_bgcolor="#0a0e1a", plot_bgcolor="#0a0e1a",
                font={"family":"Syne","color":"#e2e8f0"},
                height=300, margin=dict(l=20,r=20,t=20,b=20),
                xaxis={"tickfont":{"color":"#e2e8f0"}},
                yaxis={"tickfont":{"color":"#e2e8f0"}},
            )
            st.plotly_chart(fig_corr, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════
# TAB 5 — DATA & EXPORT
# ══════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">📋 Raw OHLCV Data</div>', unsafe_allow_html=True)

    show_cols = ["Open","High","Low","Close","Volume","SMA_20","SMA_50","EMA_12","RSI_14"]
    display_df = df[[c for c in show_cols if c in df.columns]].tail(100)
    st.dataframe(
        display_df.style.format("{:.2f}"),
        use_container_width=True, height=320
    )

    st.markdown('<div class="section-header">💾 Export Options</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        csv_data = export_to_csv(df, ticker)
        st.download_button(
            label="⬇️ Download CSV (Full Data)",
            data=csv_data,
            file_name=f"{ticker}_analysis_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )
    with col2:
        indicators_csv = export_to_csv(df, ticker, only_indicators=True)
        st.download_button(
            label="⬇️ Download CSV (Indicators)",
            data=indicators_csv,
            file_name=f"{ticker}_indicators_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )
    with col3:
        report_bytes = generate_pdf_report(df, perf, info, ticker)
        st.download_button(
            label="⬇️ Download PDF Report",
            data=report_bytes,
            file_name=f"{ticker}_report_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    # Performance Table
    st.markdown('<div class="section-header">📊 Performance Summary</div>', unsafe_allow_html=True)
    perf_df = pd.DataFrame([
        {"Metric": k, "Value": v} for k,v in perf.items()
    ])
    st.dataframe(perf_df, use_container_width=True, hide_index=True)

import streamlit as st

def render_sidebar() -> dict:
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center; padding: 0.5rem 0 1.2rem;">
            <div style="font-size:1.6rem;">📈</div>
            <div style="font-size:1rem; font-weight:800; color:#e2e8f0;">StockPulse <span style="color:#00d4ff">Pro</span></div>
            <div style="font-size:0.65rem; color:#64748b; font-family:'Space Mono',monospace; letter-spacing:0.1em; margin-top:2px;">MARKET INTELLIGENCE DASHBOARD</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("**🔍 Stock Lookup**")
        ticker = st.text_input(
            "Primary Ticker",
            value="AAPL",
            placeholder="e.g. AAPL, TSLA, MSFT",
            help="Enter a valid stock ticker symbol"
        ).upper().strip()

        st.markdown("**📊 Compare With**")
        compare_input = st.text_input(
            "Comparison Tickers (comma-separated)",
            value="MSFT, GOOGL",
            placeholder="MSFT, GOOGL, TSLA"
        )
        compare = [t.strip().upper() for t in compare_input.split(",") if t.strip()]

        st.markdown("---")
        st.markdown("**⏱ Time Settings**")

        period_map = {
            "1 Week": "5d",
            "1 Month": "1mo",
            "3 Months": "3mo",
            "6 Months": "6mo",
            "1 Year": "1y",
            "2 Years": "2y",
            "5 Years": "5y",
            "Max": "max"
        }
        period_label = st.selectbox("Period", list(period_map.keys()), index=5)
        period = period_map[period_label]

        interval_map = {
            "Daily": "1d",
            "Weekly": "1wk",
            "Monthly": "1mo"
        }
        interval_label = st.selectbox("Interval", list(interval_map.keys()), index=0)
        interval = interval_map[interval_label]

        st.markdown("---")
        st.markdown("**🔬 Indicators**")
        indicators = st.multiselect(
            "Overlay Indicators",
            ["SMA 20", "SMA 50", "SMA 200", "EMA 12", "EMA 26", "VWAP", "Bollinger Bands"],
            default=["SMA 20", "SMA 50", "Bollinger Bands"]
        )

        st.markdown("---")
        st.markdown("**🎨 Theme**")
        theme = st.radio("Chart Theme", ["Dark", "Light"], horizontal=True)

        st.markdown("---")
        st.markdown("""
        <div style="font-size:0.65rem; color:#64748b; font-family:'Space Mono',monospace; text-align:center; line-height:1.8;">
            DATA: Yahoo Finance API<br>
            BUILT WITH: Streamlit + Plotly<br>
            <span style="color:#7c3aed;">v2.0.0 — StockPulse Pro</span>
        </div>
        """, unsafe_allow_html=True)

    return {
        "ticker": ticker,
        "compare": compare,
        "period": period,
        "interval": interval,
        "indicators": indicators,
        "theme": theme
    }

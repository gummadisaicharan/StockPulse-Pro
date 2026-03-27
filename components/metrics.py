import streamlit as st

def display_metrics(perf: dict, info: dict):
    """Display top-row metric cards."""
    price      = perf.get("Current Price", "N/A")
    day_chg    = perf.get("Day Change %", 0)
    mkt_cap    = info.get("marketCap", None)
    volume     = perf.get("Volume", "N/A")
    week52_hi  = perf.get("52W High", "N/A")
    week52_lo  = perf.get("52W Low", "N/A")
    pe_ratio   = info.get("trailingPE", "N/A")
    beta       = info.get("beta", "N/A")

    def fmt_cap(v):
        if v is None: return "N/A"
        if v >= 1e12: return f"${v/1e12:.2f}T"
        if v >= 1e9:  return f"${v/1e9:.2f}B"
        if v >= 1e6:  return f"${v/1e6:.2f}M"
        return f"${v:,.0f}"

    def fmt_vol(v):
        if v == "N/A": return v
        try:
            v = float(v)
            if v >= 1e9: return f"{v/1e9:.2f}B"
            if v >= 1e6: return f"{v/1e6:.2f}M"
            if v >= 1e3: return f"{v/1e3:.2f}K"
            return str(int(v))
        except: return str(v)

    chg_class = "positive" if day_chg >= 0 else "negative"
    chg_arrow = "▲" if day_chg >= 0 else "▼"

    company_name = info.get("shortName", "")

    st.markdown(f"""
    <div style="margin-bottom: 0.5rem; font-size:0.8rem; color:#64748b; font-family:'Space Mono',monospace;">
        {company_name} &nbsp;·&nbsp; {info.get('exchange','')}&nbsp;·&nbsp;{info.get('sector','')}
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(6)
    metrics = [
        ("LAST PRICE",       f"${price}" if price != "N/A" else "N/A",
                              f'{chg_arrow} {abs(day_chg):.2f}%', chg_class),
        ("MARKET CAP",       fmt_cap(mkt_cap),                    "",      ""),
        ("VOLUME",           fmt_vol(volume),                     "",      ""),
        ("52W HIGH",         f"${week52_hi}" if week52_hi != "N/A" else "N/A", "", ""),
        ("52W LOW",          f"${week52_lo}" if week52_lo != "N/A" else "N/A", "", ""),
        ("P/E RATIO",        f"{pe_ratio:.1f}" if isinstance(pe_ratio, float) else str(pe_ratio),
                              f"β {beta:.2f}" if isinstance(beta, float) else "", "neutral"),
    ]

    for col, (label, value, sub, cls) in zip(cols, metrics):
        with col:
            sub_html = f'<div class="metric-change {cls}">{sub}</div>' if sub else ""
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                {sub_html}
            </div>
            """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

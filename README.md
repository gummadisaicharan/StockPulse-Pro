# 📈 StockPulse Pro — Stock Analysis Dashboard

> A production-grade stock analysis dashboard built with **Streamlit**, **yfinance**, and **Plotly**.  
> Real-time data · 8 technical indicators · News sentiment · Multi-stock comparison · PDF reports.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 📊 **Interactive Charts** | Candlestick, Line, and Area charts with Plotly |
| 🔬 **8 Technical Indicators** | SMA, EMA, RSI, MACD, Bollinger Bands, ATR, Stochastic, VWAP |
| ⚡ **Signal Engine** | Automated BUY/SELL/HOLD signals from all indicators |
| 📰 **News Sentiment** | Real-time news with NLP sentiment scoring (TextBlob) |
| 📈 **Multi-Stock Comparison** | Normalized return comparison + correlation matrix |
| 💾 **CSV Export** | Full data and indicators-only CSV export |
| 📄 **PDF Reports** | Branded analysis reports with ReportLab |
| 🎨 **Dark/Light Theme** | Full dark and light mode support |

---

## 🗂 Project Structure

```
stock_dashboard/
│
├── app.py                      # Main Streamlit entry point
│
├── components/                 # UI components
│   ├── __init__.py
│   ├── charts.py               # All Plotly chart functions
│   ├── metrics.py              # Top metric cards
│   └── sidebar.py              # Sidebar configuration panel
│
├── utils/                      # Business logic
│   ├── __init__.py
│   ├── data_fetcher.py         # yfinance data fetching
│   ├── indicators.py           # SMA, EMA, RSI, MACD, BB, ATR, Stoch, VWAP
│   ├── performance.py          # Sharpe, drawdown, volatility
│   ├── signals.py              # Automated signal generation
│   └── sentiment.py            # News + NLP sentiment analysis
│
├── exports/                    # Export functionality
│   ├── __init__.py
│   ├── csv_exporter.py         # CSV download
│   └── report_generator.py     # PDF report (ReportLab)
│
├── assets/                     # Static assets (icons, images)
│
├── .streamlit/
│   └── config.toml             # Streamlit theme config
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Installation

```bash
# 1. Clone / navigate to project
cd stock_dashboard

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download TextBlob corpus (one-time)
python -m textblob.download_corpora

# 5. Run the dashboard
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## 📊 Technical Indicators Explained

| Indicator | Signal Logic |
|---|---|
| **RSI (14)** | < 30 → BUY (oversold) · > 70 → SELL (overbought) |
| **MACD** | MACD > Signal → BUY · MACD < Signal → SELL |
| **SMA 20/50** | SMA20 > SMA50 → Golden Cross (BUY) |
| **SMA 200** | Price > SMA200 → Long-term uptrend (BUY) |
| **Bollinger Bands** | Price < Lower Band → BUY · Price > Upper Band → SELL |
| **Stochastic %K** | < 20 → BUY · > 80 → SELL |
| **ATR** | Measures volatility, used for stop-loss sizing |
| **VWAP** | Volume-weighted average price, intraday fair value |

---

## 🎯 Resume Highlights

- **Financial domain knowledge**: Implemented 8 industry-standard technical indicators from scratch using NumPy/Pandas
- **NLP integration**: News sentiment analysis pipeline using TextBlob with keyword-based fallback
- **Data visualization**: Complex multi-panel interactive charts with Plotly (candlestick, MACD, correlation heatmap)
- **Modular architecture**: Clean separation of concerns (data, indicators, UI, exports)
- **Export pipeline**: Both CSV and PDF report generation (ReportLab)
- **Production UX**: Custom CSS design system, responsive layout, dark/light theming

---

## 🛠 Tech Stack

- **Frontend**: Streamlit + custom CSS design system
- **Charting**: Plotly (candlestick, line, heatmap, gauge)
- **Data**: yfinance (Yahoo Finance API)
- **Indicators**: Pure NumPy/Pandas implementation
- **NLP**: TextBlob sentiment analysis
- **PDF**: ReportLab

---

## ⚠️ Disclaimer

This dashboard is for **educational and informational purposes only**.  
It does not constitute financial advice. Always conduct your own research before making investment decisions.

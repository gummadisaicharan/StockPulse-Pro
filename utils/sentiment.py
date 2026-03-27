import yfinance as yf
from datetime import datetime, timedelta

def get_news_sentiment(ticker: str) -> list:
    """
    Fetch recent news from yfinance and score sentiment using TextBlob.
    Falls back gracefully if TextBlob is not installed.
    """
    try:
        stock = yf.Ticker(ticker)
        news  = stock.news or []
    except:
        return []

    try:
        from textblob import TextBlob
        def score(text):
            return TextBlob(text).sentiment.polarity
    except ImportError:
        # Simple keyword-based fallback
        POSITIVE = ["gain","rise","rally","beat","record","surge","up","growth","profit","strong","buy","bullish","upgrade","positive","high","boost"]
        NEGATIVE = ["fall","drop","loss","miss","decline","down","crash","weak","sell","bearish","downgrade","negative","low","cut","risk","trouble"]
        def score(text):
            t = text.lower()
            pos = sum(w in t for w in POSITIVE)
            neg = sum(w in t for w in NEGATIVE)
            total = pos + neg
            return (pos - neg) / total if total > 0 else 0.0

    results = []
    for item in news[:10]:
        title     = item.get("title", "")
        publisher = item.get("publisher", "Unknown")
        publish_time = item.get("providerPublishTime", 0)

        try:
            dt = datetime.fromtimestamp(publish_time)
            time_str = dt.strftime("%b %d, %Y")
        except:
            time_str = "N/A"

        sentiment_score = score(title)

        results.append({
            "title":     title,
            "publisher": publisher,
            "time":      time_str,
            "sentiment": round(sentiment_score, 4),
            "url":       item.get("link", "")
        })

    return results

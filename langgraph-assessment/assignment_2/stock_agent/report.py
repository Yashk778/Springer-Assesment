from .state import StockState


def generate_report(state: StockState) -> StockState:
    try:
        ticker = state["ticker"]
        current_price = state["current_price"]
        sma_10 = state["sma_10"]
        sma_20 = state["sma_20"]
        rsi_14 = state["rsi_14"]
        recommendation = state["recommendation"]

        report = f"""
==================================================
           STOCK MARKET ANALYSIS
==================================================

Ticker: {ticker}

Current Price : ${current_price:.2f}
SMA (10-day)  : ${sma_10:.2f}
SMA (20-day)  : ${sma_20:.2f}
RSI (14-day)  : {rsi_14:.2f}

Recommendation: {recommendation}

--------------------------------------------------
Technical Analysis:
- Price vs SMA 10: {"Above" if current_price > sma_10 else "Below"}
- Price vs SMA 20: {"Above" if current_price > sma_20 else "Below"}
- SMA 10 vs SMA 20: {"Above" if sma_10 > sma_20 else "Below"}
- RSI Status: {
    "Overbought" if rsi_14 > 70
    else "Oversold" if rsi_14 < 30
    else "Neutral"
}

==================================================
"""

        return {
            **state,
            "report": report,
            "error": None
        }

    except Exception as e:
        return {
            **state,
            "error": f"Failed to generate report: {str(e)}"
        }
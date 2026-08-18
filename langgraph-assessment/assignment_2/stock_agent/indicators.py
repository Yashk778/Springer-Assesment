import pandas as pd

from .state import StockState


def calculate_indicators(state: StockState) -> StockState:
    data = state["data"]

    try:
        # Get closing prices
        close = data["Close"]

        # Handle yfinance MultiIndex format
        if isinstance(close, pd.DataFrame):
            close = close.iloc[:, 0]

        close = close.dropna()


        # Calculate Simple Moving Averages
        sma_10 = close.rolling(window=10).mean()
        sma_20 = close.rolling(window=20).mean()

        # Calculate RSI
        delta = close.diff()

        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(window=14).mean()
        avg_loss = loss.rolling(window=14).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))

        # Get latest values
        current_price = float(close.iloc[-1])
        latest_sma_10 = float(sma_10.iloc[-1])
        latest_sma_20 = float(sma_20.iloc[-1])
        latest_rsi = float(rsi.iloc[-1])

        return {
            **state,
            "current_price": current_price,
            "sma_10": latest_sma_10,
            "sma_20": latest_sma_20,
            "rsi_14": latest_rsi,
            "error": None
        }

    except Exception as e:
        return {
            **state,
            "error": f"Failed to calculate indicators: {str(e)}"
        }
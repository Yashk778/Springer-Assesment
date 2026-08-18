import yfinance as yf

from .state import StockState


def fetch_stock_data(state: StockState) -> StockState:
    ticker = state["ticker"]

    try:
        data = yf.download(
            ticker,
            period="60d",
            progress=False,
            auto_adjust=False
        )

        if data.empty:
            return {
                **state,
                "error": f"No data found for ticker: {ticker}"
            }

        return {
            **state,
            "data": data,
            "error": None
        }

    except Exception as e:
        return {
            **state,
            "error": f"Failed to fetch stock data: {str(e)}"
        }